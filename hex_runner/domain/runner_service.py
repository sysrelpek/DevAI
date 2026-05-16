import subprocess
import os

class LocalExecutionRunnerService:
    def __init__(self, project_root: str):
        self.project_root = project_root

    def execute_test_suite(self, test_file_relative_path: str) -> dict:
        absolute_test_path = os.path.normpath(os.path.join(self.project_root, test_file_relative_path))
        
        if not os.path.exists(absolute_test_path):
            return {
                "success": False,
                "output": f"❌ [RUNNER LOG] Target unit test file execution matrix missing: {test_file_relative_path}\nCreate this unit test file within your outside project directory target folder path to activate testing validation checks."
            }
            
        try:
            result = subprocess.run(
                ["python", test_file_relative_path], cwd=self.project_root,
                capture_output=True, text=True, timeout=20
            )
            if result.returncode == 0:
                return {"success": True, "output": "🟢 [ALL UNIT TESTS PASSED] The codebase compiles and targets assertions cleanly."}
            else:
                return {"success": False, "output": f"🔴 [TEST SUITE COMPLIANCE CRASH]\n{result.stdout}\n{result.stderr}".strip()}
        except Exception as e:
            return {"success": False, "output": f"❌ [PROCESS PIPELINE ERROR]: {str(e)}"}
