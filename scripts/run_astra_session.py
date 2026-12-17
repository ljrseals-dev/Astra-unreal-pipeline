"""Boot a codex-sandbox session with the Astra prompt profile and astra-unreal workspace."""
from pathlib import Path

# These imports assume the parent codex-sandbox package layout.
try:
    from backend.agent.session import AgentSession
    from backend.prompts.astra_master import ASTRA_MASTER_SYSTEM_PROMPT
except ImportError:
    print("Run this from a codex-sandbox checkout that includes the Astra files.")
    raise SystemExit(1)


def main() -> None:
    workspace = Path("workspaces/astra-unreal").resolve()
    session = AgentSession(
        workspace=workspace,
        system_prompt=ASTRA_MASTER_SYSTEM_PROMPT,
        tools=[
            "list_dir",
            "read_file",
            "write_file",
            "run_command",
            "search_files",
            "apply_patch",
            "browse_url",
        ],
    )
    session.run()


if __name__ == "__main__":
    main()
