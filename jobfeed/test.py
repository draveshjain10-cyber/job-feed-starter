import subprocess
import sys
import venv as stdlib_venv
from pathlib import Path


class venv:
    """Create and manage a virtual environment."""

    def __init__(self, path="venv"):
        self.path = Path(path)

    def create(self):
        """Create the virtual environment with pip available."""
        stdlib_venv.EnvBuilder(with_pip=True).create(self.path)

    def python(self):
        """Return the virtual environment's Python executable."""
        if sys.platform == "win32":
            return self.path / "Scripts" / "python.exe"
        return self.path / "bin" / "python"

    def pip(self, *packages):
        """Install packages in the virtual environment."""
        if not packages:
            raise ValueError("At least one package is required")
        subprocess.run(
            [str(self.python()), "-m", "pip", "install", *packages],
            check=True,
        )

    def test(self):
        """Run pytest in the virtual environment."""
        subprocess.run([str(self.python()), "-m", "pytest", "-q"], check=True)


if __name__ == "__main__":
    environment = venv()
    environment.create()
    environment.pip("pytest", "flask", "gunicorn")
    environment.test()

