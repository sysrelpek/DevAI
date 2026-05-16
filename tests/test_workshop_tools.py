import unittest
import os
import shutil
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from hex_toolbox.domain.toolbox_service import WorkshopToolboxService

class TestExternalWorkshopTools(unittest.TestCase):
    def setUp(self):
        self.ext_dir = os.path.abspath("./simulated_external_project")
        os.makedirs(self.ext_dir, exist_ok=True)
        self.src_dir = os.path.join(self.ext_dir, "src")
        os.makedirs(self.src_dir, exist_ok=True)
        
        with open(os.path.join(self.ext_dir, "README.md"), "w") as f:
            f.write("# External Target Application Blueprint")
        with open(os.path.join(self.src_dir, "main.py"), "w") as f:
            f.write("def run_core_pipeline():\n    return 'Hello World'\n")
            
        self.out_snapshot = os.path.abspath("./workspace_snapshot_result.txt")

    def tearDown(self):
        if os.path.exists(self.ext_dir): shutil.rmtree(self.ext_dir)
        if os.path.exists(self.out_snapshot): os.remove(self.out_snapshot)

    def test_ascii_tree_on_external_path(self):
        service = WorkshopToolboxService(target_dir=self.ext_dir)
        tree_output = service.generate_ascii_tree_layout()
        self.assertIn("simulated_external_project/", tree_output)
        self.assertIn("README.md", tree_output)

    def test_codebase_flattener_writes_file_externally(self):
        service = WorkshopToolboxService(target_dir=self.ext_dir)
        log_message = service.flatten_codebase_to_file(self.out_snapshot)
        self.assertIn("✅", log_message)
        self.assertTrue(os.path.exists(self.out_snapshot))
