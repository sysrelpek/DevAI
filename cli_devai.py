import sys
import os
import argparse

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from hex_toolbox.domain.toolbox_service import WorkshopToolboxService

def run_devai_cli():
    parser = argparse.ArgumentParser(description="🛠️ DevAI Command-Line Workspace Toolkit Interface")
    parser.add_argument("command", choices=["tree", "flatten"], help="Workshop utility tool selection action.")
    parser.add_argument("--path", type=str, required=True, help="Absolute folder directory string target path.")
    parser.add_argument("--output", type=str, default=None, help="Output target snapshot filename.")

    args = parser.parse_args()

    if not os.path.exists(args.path):
        print(f"❌ [CLI ERROR] Path context target target specified does not exist: '{args.path}'")
        sys.exit(1)

    toolbox = WorkshopToolboxService(target_dir=args.path)

    if args.command == "tree":
        print(toolbox.generate_ascii_tree_layout())
    elif args.command == "flatten":
        if not args.output:
            print("❌ [CLI ERROR] The 'flatten' execution requires an explicit --output file parameter path destination.")
            sys.exit(1)
        print(toolbox.flatten_codebase_to_file(output_txt_path=args.output))

if __name__ == "__main__":
    run_devai_cli()
