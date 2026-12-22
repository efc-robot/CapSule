"""In-memory transport for exercising archived SolClient contracts.

No socket is opened. The owner replies are synthetic and do not validate the
physical station, server implementation, installed SDK or actual recording.
"""
import builtins
from contextlib import contextmanager
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import socket
import socketserver  # Load before patching connection functions.
from types import SimpleNamespace
from unittest.mock import patch

import yaml

from scripts import capsule_loader

ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "archive/source/65-real"
MANIFEST = ROOT / "skills/real/ex00165-sdk-session/0.1.0/skill.yaml"
IDENTITY = "test_offline_device"


class Transport:
    def __init__(self):
        self.calls = []
        self.generation = [1, 2]
        self.session = "synthetic-session"
        self.recording = True
        self.locked = False
        self.armed = False
        self.files = {}
        self.results = {}
        self.force_error = None

    def request(self, root, packet):
        self.calls.append(deepcopy(packet))
        op = packet["op"]
        if self.force_error:
            return {"ok": False, "error": self.force_error}
        if op != "status" and packet.get("session") != self.session:
            return {"ok": False, "error": "foreign or expired session"}
        if op == "status":
            result = dict(mode="owner", session=self.session, generation=self.generation.copy(),
                          motor_api=True, motion_locked=self.locked,
                          state=dict(serial=IDENTITY, recording="synthetic-take",
                                     recording_healthy=self.recording))
        elif op == "observe":
            positions = {f"{side}_arm_joint{i}": 0.0
                         for side in ("left", "right") for i in range(1, 7)}
            positions.update(left_arm_gripper=0.0, right_arm_gripper=0.0, lift_joint=.5)
            result = dict(received_s=100.0, positions=positions, sdk_reported_mode="UNSET",
                          source_timestamp_verified=False)
        elif op == "read":
            if packet["method"] != "state.get_all_joint_states":
                return {"ok": False, "error": "not an installed read API"}
            result = dict(received=100.0, data={"name": ["lift_joint"], "position": [.5]})
        elif op == "rgbd":
            result = {key: dict(path=f"synthetic/{key}.bin", sha256=hashlib.sha256(key.encode()).hexdigest(),
                                bytes=8, stamp=99.95, received=100., frame=key,
                                format="fixture", payload_start=0) for key in ("head", "depth", "left", "right")}
            result["skew_s"] = 0.0
        elif op == "release":
            if self.armed or self.recording:
                return {"ok": False, "error": "not an idle never-armed session"}
            result = {"exiting": True}
        elif op == "preflight":
            plan = self.files[("plans", packet["id"] + ".json")]
            digest = hashlib.sha256(json.dumps(plan, sort_keys=True, separators=(",", ":"),
                                               allow_nan=False).encode()).hexdigest()
            result = dict(id=packet["id"], kind=plan["command"]["kind"],
                          sha256=digest, expires=plan["expires"])
        elif op == "run":
            if packet["id"] in self.results:
                return {"ok": False, "error": "already submitted; query result"}
            self.results[packet["id"]] = dict(outcome="pending", session=self.session,
                                             sha256=packet["sha256"])
            result = dict(id=packet["id"], accepted=True, verified=False)
        elif op == "result":
            if packet["id"] not in self.results:
                return {"ok": False, "error": "unknown request"}
            result = self.results[packet["id"]]
        else:
            raise ValueError("Unexpected offline operation")
        return {"ok": True, "result": deepcopy(result)}

    def write(self, path, document):
        key = (path.parent.name, path.name)
        if key in self.files:
            raise FileExistsError(path.name)
        self.files[key] = deepcopy(document)


@contextmanager
def fixture_imports(transport):
    """Provide only unavailable calibration and the synthetic owner transport."""
    original_import = builtins.__import__
    original_read = Path.read_bytes

    def read(path):
        if path == SOURCE_ROOT / "calibration.json":
            return json.dumps({"limits": [[-2.] * 6, [2.] * 6]}).encode()
        return original_read(path)

    def imported(name, globals=None, locals=None, fromlist=(), level=0):
        module = original_import(name, globals, locals, fromlist, level)
        if name == "sdk65_runtime":
            module.SERIAL = IDENTITY
            module.request = transport.request
        return module

    with patch.object(Path, "read_bytes", read), patch.object(builtins, "__import__", imported), \
            patch.object(socket.socket, "connect", side_effect=RuntimeError("Offline socket forbidden")), \
            patch.object(socket.socket, "connect_ex", side_effect=RuntimeError("Offline socket forbidden")):
        yield


@contextmanager
def owner_fixture():
    transport = Transport()
    source = yaml.safe_load(MANIFEST.read_text())["source"]
    with fixture_imports(transport):
        with capsule_loader.pinned_module(SOURCE_ROOT / "sdk65_sol_client.py", SOURCE_ROOT,
                                          "sdk65_sol_client", source["public_sha256"]) as module:
            module._write_new = transport.write
            module.time = SimpleNamespace(time=lambda: 100.)
            module.uuid = SimpleNamespace(uuid4=lambda: SimpleNamespace(hex="synthetic"))
            owner = module.SolClient(Path("synthetic-runtime"))
            yield owner, transport, module


def reject(operation, message):
    """Require the original client to propagate a refused request."""
    try:
        operation()
    except RuntimeError as exc:
        if str(exc) != message:
            raise
        return str(exc)
    raise ValueError("Expected refusal did not occur")
