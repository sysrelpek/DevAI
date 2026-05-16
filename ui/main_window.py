import tkinter as tk
import os
import re
from ui.components.project_selector import DevAIProjectSelector
from ui.components.custom_terminal import DevAICustomTerminal
from hex_toolbox.domain.toolbox_service import WorkshopToolboxService
from hex_agent.domain.agent_service import OfficeAgentService
from hex_git.domain.git_service import GitTrackingService
from hex_runner.domain.runner_service import LocalExecutionRunnerService

class DevAIMainWindow:
    def __init__(self, root):
        self.root = root
        self.setup_ui_layout()

    def setup_ui_layout(self):
        # Base frame grids
        self.root.grid_rowconfigure(2, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        # 1. Project Selector Component
        self.selector = DevAIProjectSelector(self.root, on_path_changed_callback=self.handle_workspace_shift)
        self.selector.grid(row=0, column=0, padx=10, pady=5, sticky="ew")

        # 2. Controls Sub-Panel Frame
        self.controls_frame = tk.Frame(self.root, pady=5)
        self.controls_frame.grid(row=1, column=0, padx=10, pady=5, sticky="ew")

        self.tree_btn = tk.Button(self.controls_frame, text="Generate ASCII Tree", command=self.run_tree_tool, bg="#252526", fg="white")
        self.tree_btn.pack(side=tk.LEFT, padx=5)

        self.flat_btn = tk.Button(self.controls_frame, text="Flatten Codebase to File", command=self.run_flatten_tool, bg="#252526", fg="white")
        self.flat_btn.pack(side=tk.LEFT, padx=5)

        self.glue_btn = tk.Button(self.controls_frame, text="Glue Docstrings", command=self.run_glue_tool, bg="#252526", fg="white")
        self.glue_btn.pack(side=tk.LEFT, padx=5)
        
        self.offline_var = tk.BooleanVar(value=True)
        self.offline_chk = tk.Checkbutton(self.controls_frame, text="Offline Mock AI Engine", variable=self.offline_var)
        self.offline_chk.pack(side=tk.RIGHT, padx=10)

        self.heal_btn = tk.Button(self.controls_frame, text="🐝 Run Self-Healing Agent Loop", command=self.run_healing_agent_pipeline, bg="#0E639C", fg="white", font=("Helvetica", 10, "bold"))
        self.heal_btn.pack(side=tk.RIGHT, padx=5)

        # 3. Custom Terminal Output Component
        self.terminal = DevAICustomTerminal(self.root)
        self.terminal.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")
        self.terminal.log("DevAI Initialization Ready. Select an external path target workspace directory to begin.", "SUCCESS")

    def handle_workspace_shift(self, new_path):
        self.terminal.log(f"Switched operational workspace path scope target to: {new_path}", "INFO")

    def get_services(self):
        target_path = self.selector.get_selected_path()
        if not target_path or not os.path.exists(target_path):
            self.terminal.log("Error: Absolute external workspace path target specified does not exist.", "ERROR")
            return None
        return {
            "toolbox": WorkshopToolboxService(target_path),
            "agent": OfficeAgentService(target_path, "devai-desktop-session"),
            "git": GitTrackingService(target_path),
            "runner": LocalExecutionRunnerService(target_path),
            "path": target_path
        }

    def run_tree_tool(self):
        srv = self.get_services()
        if srv:
            self.terminal.clear()
            self.terminal.log("Generating visual workspace layout tree map...", "INFO")
            self.terminal.log(srv["toolbox"].generate_ascii_tree_layout(), "SUCCESS")

    def run_flatten_tool(self):
        srv = self.get_services()
        if srv:
            dest_out = os.path.join(srv["path"], "devai_codebase_snapshot.txt")
            self.terminal.log(f"Compressing file context matrix parameters...", "INFO")
            res_msg = srv["toolbox"].flatten_codebase_to_file(dest_out)
            self.terminal.log(res_msg, "SUCCESS" if "✅" in res_msg else "ERROR")

    def run_glue_tool(self):
        srv = self.get_services()
        if srv:
            self.terminal.clear()
            self.terminal.log("Extracting inline docstring data tags via abstract node trees...", "INFO")
            self.terminal.log(srv["toolbox"].glue_inline_docstrings(), "INFO")

    def run_healing_agent_pipeline(self):
        srv = self.get_services()
        if not srv: return

        self.terminal.clear()
        self.terminal.log("Engaging 4-Hexagon Autonomous Self-Healing Graph Loop Framework...", "WARNING")
        
        # 1. Background testing metrics diagnostics extraction
        test_diag = srv["runner"].execute_test_suite("test_harness.py")
        self.terminal.log(test_diag["output"], "INFO" if test_diag["success"] else "WARNING")
        
        # 2. Local context collection
        diffs = srv["git"].get_active_code_diffs()
        tree_map = srv["toolbox"].generate_ascii_tree_layout()
        flat_code = srv["toolbox"].flatten_source_code()
        
        # 3. Agent assembly instructions
        instruction = "Refactor file architectures or resolve failing assertions inside the project directory snapshot structures safely."
        directive = f"USER REFACTOR COMMAND:\n{instruction}\n\nTEST LOG DIAGNOSTICS:\n{test_diag['output']}\n\nGit Diffs:\n{diffs}\n\nFORMAT: Wrap writes in TARGET_FILE / CONTENT_START / CONTENT_END markers."
        
        payload = srv["agent"].compile_cached_mega_prompt(tree_map, flat_code, directive)
        
        # 4. Gateway selection switch
        if self.offline_var.get():
            self.terminal.log("Connecting internal pipeline execution layers to Offline Mock LLM Adapter...", "INFO")
            from hex_agent.adapters.mock_llm_adapter import MockLLMAdapter
            gateway = MockLLMAdapter(fail_rate=0.0)
        else:
            self.terminal.log("Routing operational vectors down to Live Cloud xAI Grok API Gateway...", "INFO")
            from hex_agent.adapters.grok_llm_adapter import GrokLLMAdapter
            try: gateway = GrokLLMAdapter(session_id=srv["agent"].session_id)
            except Exception as e: self.terminal.log(str(e), "ERROR"); return

        try:
            grok_reply = gateway.transmit_payload(payload)
            self.terminal.log("Server data stream received cleanly.", "SUCCESS")
        except Exception as e:
            self.terminal.log(str(e), "ERROR"); return

        srv["agent"].commit_transaction_to_log(instruction, grok_reply)
        
        # 5. Regex processing and local filesystem application
        pattern = re.compile(r"TARGET_FILE:\s*(?P<filename>[^\n]+)\s*\nCONTENT_START\n(?P<code>.*?)\nCONTENT_END", re.DOTALL)
        match = pattern.search(grok_reply)
        
        if match:
            rel_file = match.group("filename").strip()
            code_body = match.group("code")
            abs_target = os.path.normpath(os.path.join(srv["path"], rel_file))
            try:
                os.makedirs(os.path.dirname(abs_target), exist_ok=True)
                with open(abs_target, "w", encoding="utf-8") as fh:
                    fh.write(code_body)
                self.terminal.log(f"Successfully applied isolated text adjustments to: {rel_file}", "SUCCESS")
                
                # 6. Autonomous verification ring check
                post_diag = srv["runner"].execute_test_suite("test_harness.py")
                self.terminal.log(post_diag["output"], "SUCCESS" if post_diag["success"] else "ERROR")
                if post_diag["success"]:
                    git_msg = srv["git"].commit_workspace_changes("Healed patch committed via DevAI workspace graph engine loop automation.")
                    self.terminal.log(git_msg, "SUCCESS")
            except Exception as e:
                self.terminal.log(f"Filesystem alteration failed: {str(e)}", "ERROR")
        else:
            self.terminal.log("Grok returned textual comments only. No file patch transformations executed.", "WARNING")
