"""
SimSpark / rcssserver3d protocol adapter (stubs).

References:
- Rules index: https://ssim.robocup.org/3d-simulation/3d-rules/
- 2025 rulebook: https://ssim.robocup.org/wp-content/uploads/2025/04/Rules_RoboCupSim3D2025.pdf

Notes:
- Agents are external processes connecting via TCP (default port 3100).
- Messages use Lisp-like S-expressions in ASCII with a 32-bit length prefix.
- Agent-to-agent comms are restricted; only via server ("say" effectors) per rules.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional
import socket

@dataclass
class ConnectionConfig:
    host: str = "127.0.0.1"
    port: int = 3100
    timeout: float = 1.0

class SoccerServerClient:
    def __init__(self, cfg: ConnectionConfig):
        self.cfg = cfg
        self.sock: Optional[socket.socket] = None

    def connect(self) -> None:
        self.sock = socket.create_connection((self.cfg.host, self.cfg.port), timeout=self.cfg.timeout)

    def close(self) -> None:
        if self.sock:
            try:
                self.sock.close()
            finally:
                self.sock = None

    # --- Wire format helpers (placeholders) ---
    def send_sexpr(self, sexpr: str) -> None:
        """Encode S-expression with length prefix and send.
        TODO: implement per official wire protocol.
        """
        if not self.sock:
            raise RuntimeError("Not connected")
        data = sexpr.encode("ascii")
        # TODO: length-prefix (32-bit unsigned), then payload
        self.sock.sendall(data)

    def recv_sexpr(self) -> str:
        """Receive one length-prefixed S-expression and return as text.
        TODO: implement proper framing.
        """
        if not self.sock:
            raise RuntimeError("Not connected")
        chunk = self.sock.recv(4096)
        return chunk.decode("ascii", errors="ignore")
