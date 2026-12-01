import sys
from pathlib import Path

RUN_CONFIG = """<component name="ProjectRunConfigurationManager">
  <configuration default="false" name="{name}" type="OdinRunConfiguration" factoryName="OdinRunConfiguration">
    <option name="buildAsFile" value="false" />
    <option name="compilerOptions" value="" />
    <option name="outputPath" value="bin/{name}" />
    <option name="packageDirectoryPath" value="$ProjectFileDir$/{name}" />
    <option name="programArguments" value="" />
    <option name="projectDirectoryPath" value="$ProjectFileDir$/{name}" />
    <option name="runAfterBuild" value="true" />
    <option name="workingDirectory" value="$ProjectFileDir$/{name}" />
    <method v="2" />
  </configuration>
</component>
"""


def main():
    day = int(sys.argv[1])
    name = f"day{day:02}"
    path = Path(name)
    path.mkdir(exist_ok=True)

    main_file = path / "main.odin"
    if not main_file.exists():
        main_file.write_text(Path("odin_template.odin").read_text())

    (path / "input.txt").touch()
    (path / "input_test.txt").touch()
    # odin does not create the output folder; .gitkeep keeps it in git
    (path / "bin").mkdir(exist_ok=True)
    (path / "bin" / ".gitkeep").touch()

    # CLion run/debug configuration for this day.
    # It runs as if you were inside the day folder: build path and working
    # directory are the day folder, and the output path is relative to it.
    run_configs = Path(".idea/runConfigurations")
    run_configs.mkdir(parents=True, exist_ok=True)
    (run_configs / f"{name}.xml").write_text(RUN_CONFIG.format(name=name))


if __name__ == '__main__':
    main()
