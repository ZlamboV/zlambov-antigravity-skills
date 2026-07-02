import os
import shutil
import click

@click.group()
def main():
    """CLI for managing ZlamboV Antigravity Skills."""
    pass

@main.command()
@click.option('--global', 'is_global', is_flag=True, help='Install skills globally')
@click.option('--local', 'local_path', type=click.Path(), help='Install skills locally to the specified path')
def install(is_global, local_path):
    """Install Agent Governance Framework Skills."""
    if is_global:
        try:
            import global_skills
            source_dir = os.path.dirname(global_skills.__file__)
            target_dir = os.path.expanduser("~/.gemini/config/skills")
            os.makedirs(target_dir, exist_ok=True)
            
            for item in os.listdir(source_dir):
                if item == '__init__.py' or item.startswith('__pycache__'):
                    continue
                s = os.path.join(source_dir, item)
                d = os.path.join(target_dir, item)
                if os.path.isdir(s):
                    if os.path.exists(d):
                        shutil.rmtree(d)
                    shutil.copytree(s, d)
                else:
                    shutil.copy2(s, d)
            click.echo(f"Successfully installed global skills to {target_dir}")
        except ImportError:
            click.echo("Error: global_skills package not found. Is the package installed correctly?")
            
    elif local_path:
        try:
            import project_templates
            source_dir = os.path.dirname(project_templates.__file__)
            target_dir = os.path.join(local_path, ".agents", "skills")
            os.makedirs(target_dir, exist_ok=True)
            
            for item in os.listdir(source_dir):
                if item == '__init__.py' or item.startswith('__pycache__'):
                    continue
                s = os.path.join(source_dir, item)
                d = os.path.join(target_dir, item)
                if os.path.isdir(s):
                    if os.path.exists(d):
                        shutil.rmtree(d)
                    shutil.copytree(s, d)
                else:
                    shutil.copy2(s, d)
            click.echo(f"Successfully installed local project templates to {target_dir}")
        except ImportError:
            click.echo("Error: project_templates package not found.")
    else:
        click.echo("Please specify either --global or --local <path>")

if __name__ == '__main__':
    main()
