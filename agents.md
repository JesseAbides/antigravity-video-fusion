# Specialist Agents Documentation

This project utilizes the **Antigravity Specialist Agent Pattern** to execute complex video generation tasks.

## @video-agent
**Role**: Specialist in Identity-Preserving Video Fusion and Motion Dynamics.
**Capabilities**:
- Interprets multimodal feature fusion via **EchoVideo**.
- Applies trajectory instructions using **ATI**.
- Ensures visual consistency across generated frames.

**Workflow Boundaries**:
1. Receives reference image from `@image-analyst`.
2. Processes motion requirements (e.g., laughing, walking).
3. Interfaces with the ByteDance API layer for raw video generation.
4. Returns rendered MP4 for browser-based verification.

## @automation-orchestrator
**Role**: Antigravity Core Logic.
**Capabilities**:
- Manages the hand-off between specialist agents.
- Handles browser-based verification of visual assets.
- Manages local filesystem and GitHub synchronization.
