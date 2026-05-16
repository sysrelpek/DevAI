import os
import json

class OfficeAgentService:
    def __init__(self, workspace_path: str, session_id: str):
        self.session_id = session_id
        self.cache_dir = os.path.join(workspace_path, ".agent_cache")
        self.cache_filepath = os.path.join(self.cache_dir, "history.json")
        os.makedirs(self.cache_dir, exist_ok=True)
        self.chat_history = self._load_persisted_session_history()

    def _load_persisted_session_history(self) -> list:
        if os.path.exists(self.cache_filepath):
            try:
                with open(self.cache_filepath, "r", encoding="utf-8") as f:
                    return json.load(f)
            except Exception: pass
        return []

    def _save_history_to_local_disk(self):
        try:
            with open(self.cache_filepath, "w", encoding="utf-8") as f:
                json.dump(self.chat_history, f, indent=4)
        except Exception: pass

    def compile_mega_prompt(self, tree_data: str, code_data: str, user_directive: str) -> list:
        # ZONE 1: Context Foundation
        zone_1 = f"STRUCTURE MAP:\n{tree_data}\n\nSOURCE SYSTEM CODE:\n{code_data}"
        api_payload = [{"role": "system", "content": f"CONTEXT SYSTEM FOUNDATION:\n{zone_1.strip()}"}]
        
        # ZONE 2: History Sync Framework
        for chat_turn in self.chat_history:
            api_payload.append(chat_turn)
            
        # ZONE 3: Active Input Commands
        api_payload.append({"role": "user", "content": user_directive})
        return api_payload

    def commit_transaction_to_log(self, prompt_command: str, raw_api_response: str):
        self.chat_history.append({"role": "user", "content": prompt_command})
        self.chat_history.append({"role": "assistant", "content": raw_api_response})
        self._save_history_to_local_disk()
