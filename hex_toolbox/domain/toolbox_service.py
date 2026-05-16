import os
import ast

class WorkshopToolboxService:
    def __init__(self, target_dir: str):
        self.target_dir = target_dir
        self.ignore_dirs = {'.git', '__pycache__', 'venv', 'node_modules', '.agent_cache'}

    def flatten_codebase_to_file(self, output_txt_path: str, allowed_extensions=None) -> str:
        if allowed_extensions is None:
            allowed_extensions = {'.py', '.sh', '.json', '.md', '.yaml', '.yml', '.sql'}
            
        flattened_blocks = [f"================================================================\n📦 CODEBASE SNAPSHOT FOR: {os.path.abspath(self.target_dir)}\n================================================================\n\n"]
        
        for root, dirs, files in os.walk(self.target_dir):
            dirs[:] = [d for d in dirs if d not in self.ignore_dirs]
            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext in allowed_extensions:
                    full_file_path = os.path.join(root, file)
                    relative_path = os.path.relpath(full_file_path, self.target_dir)
                    try:
                        with open(full_file_path, 'r', encoding='utf-8', errors='ignore') as f:
                            flattened_blocks.append(f"### 📄 FILE_PATH: {relative_path}\n```\n{f.read()}\n```\n\n")
                    except Exception as e:
                        flattened_blocks.append(f"### ❌ ERROR READING: {relative_path}\nReason: {str(e)}\n\n")
                        
        try:
            os.makedirs(os.path.dirname(os.path.abspath(output_txt_path)), exist_ok=True)
            with open(output_txt_path, 'w', encoding='utf-8') as out_f:
                out_f.write("".join(flattened_blocks))
            return f"✅ [WORKSHOP SUCCESS] Codebase flattened and saved to: {output_txt_path}"
        except Exception as e:
            return f"❌ [WORKSHOP ERROR] Failed to write flattened file: {str(e)}"

    def generate_ascii_tree_layout(self) -> str:
        output_lines = [f"📂 {os.path.basename(os.path.abspath(self.target_dir))}/"]
        def _build_tree_recursive(current_directory_path, layout_prefix=""):
            try: items = sorted(os.listdir(current_directory_path))
            except PermissionError: return
            visible_items = [item for item in items if item not in self.ignore_dirs]
            total_items = len(visible_items)
            for index, item in enumerate(visible_items):
                is_last_item = (index == total_items - 1)
                full_item_path = os.path.join(current_directory_path, item)
                branch_connector = "└── " if is_last_item else "├── "
                output_lines.append(f"{layout_prefix}{branch_connector}{item}")
                if os.path.isdir(full_item_path):
                    _build_tree_recursive(full_item_path, layout_prefix + ("    " if is_last_item else "│   "))
        _build_tree_recursive(self.target_dir)
        return "\n".join(output_lines)

    def flatten_source_code(self) -> str:
        flat_data = []
        for root, dirs, files in os.walk(self.target_dir):
            dirs[:] = [d for d in dirs if d not in self.ignore_dirs]
            for file in files:
                if file.endswith(('.py', '.sh', '.json', '.md')):
                    path = os.path.join(root, file)
                    rel = os.path.relpath(path, self.target_dir)
                    try:
                        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                            flat_data.append(f"### FILE: {rel}\n```python\n{f.read()}\n```\n")
                    except Exception: pass
        return "\n".join(flat_data)

    def glue_inline_docstrings(self) -> str:
        doc_manifest = ["# Automated Codebase Documentation Blueprint\n"]
        for root, dirs, files in os.walk(self.target_dir):
            dirs[:] = [d for d in dirs if d not in self.ignore_dirs]
            for file in files:
                if file.endswith('.py'):
                    path = os.path.join(root, file)
                    rel = os.path.relpath(path, self.target_dir)
                    try:
                        with open(path, "r", encoding="utf-8") as f:
                            node = ast.parse(f.read())
                        file_doc = ast.get_docstring(node)
                        if file_doc:
                            doc_manifest.append(f"## Module: {rel}\n> {file_doc}\n")
                        for item in node.body:
                            if isinstance(item, ast.FunctionDef):
                                func_doc = ast.get_docstring(item)
                                if func_doc:
                                    doc_manifest.append(f"### Function: `{item.name}()`\n> {func_doc}\n")
                    except Exception: pass
        return "\n".join(doc_manifest)
