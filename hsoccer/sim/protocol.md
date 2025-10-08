# SimSpark / rcssserver3d Protocol Notes (stub)

- Transport: TCP (default 3100 for agents, 3200 for monitor).
- Payloads: S-expression messages, single-byte ASCII with 32-bit length prefix.
- Comms limits: **use only server-mediated 'say'** messages for agent-to-agent comms per rules.

When you implement the codec, cite the precise rulebook sections about cycle time and message size.
