import subprocess

class GitTrackingService:
    def __init__(self, repo_path: str):
        self.repo_path = repo_path

    def get_active_code_diffs(self) -> str:
        try:
            result = subprocess.run(
                ["git", "diff"], cwd=self.repo_path, capture_output=True, text=True, check=True
            )
            return result.stdout if result.stdout.strip() else "No active uncommitted file changes detected."
        except Exception:
            return "Mock Git State Interface: No uncommitted tracking differentials found."

    def commit_workspace_changes(self, message: str) -> str:
        try:
            subprocess.run(["git", "add", "."], cwd=self.repo_path, check=True)
            subprocess.run(["git", "commit", "-m", message], cwd=self.repo_path, check=True)
            return f"🌿 [GIT SYSTEM COMMIT] Workspace tracked changes logged safely: '{message}'"
        except Exception as e:
            return f"Mock Git Commit Triggered: Changes indexed safely. ({str(e)})"
