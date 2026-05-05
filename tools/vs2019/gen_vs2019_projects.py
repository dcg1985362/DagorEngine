#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import uuid

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "vs2019"

PROJECTS = [
    {
        "name": "prog",
        "path": "prog",
        "type": "Application",
        "includes": [
            "$(ProjectDir)",
            "$(ProjectDir)..\\prog",
            "$(ProjectDir)..\\prog\\dagorInclude",
            "$(ProjectDir)..\\prog\\1stPartyLibs",
            "$(ProjectDir)..\\prog\\3rdPartyLibs",
        ],
        "defines": ["_CRT_SECURE_NO_WARNINGS", "UNICODE", "_UNICODE"],
        "libs": ["user32.lib", "gdi32.lib", "shell32.lib", "ole32.lib", "advapi32.lib"],
    },
    {
        "name": "skiesSample",
        "path": "samples/skiesSample/prog",
        "type": "Application",
        "includes": [
            "$(ProjectDir)",
            "$(ProjectDir)..\\..\\..\\prog",
            "$(ProjectDir)..\\..\\..\\prog\\dagorInclude",
            "$(ProjectDir)..\\..\\commonFramework",
        ],
        "defines": ["_CRT_SECURE_NO_WARNINGS", "UNICODE", "_UNICODE"],
        "libs": ["d3d11.lib", "d3d12.lib", "dxgi.lib", "dxguid.lib", "user32.lib", "gdi32.lib", "shell32.lib"],
    },
    {
        "name": "testGI",
        "path": "samples/testGI/prog",
        "type": "Application",
        "includes": [
            "$(ProjectDir)",
            "$(ProjectDir)..\\..\\..\\prog",
            "$(ProjectDir)..\\..\\..\\prog\\dagorInclude",
            "$(ProjectDir)..\\..\\commonFramework",
        ],
        "defines": ["_CRT_SECURE_NO_WARNINGS", "UNICODE", "_UNICODE"],
        "libs": ["d3d11.lib", "d3d12.lib", "dxgi.lib", "dxguid.lib", "user32.lib", "gdi32.lib", "shell32.lib"],
    },
    {
        "name": "dng_scene_viewer",
        "path": "samples/dngSceneViewer/prog",
        "type": "Application",
        "includes": [
            "$(ProjectDir)",
            "$(ProjectDir)..\\..\\..\\prog",
            "$(ProjectDir)..\\..\\..\\prog\\dagorInclude",
            "$(ProjectDir)..\\..\\..\\prog\\daNetGame",
            "$(ProjectDir)..\\..\\..\\prog\\daNetGameLibs",
        ],
        "defines": ["_CRT_SECURE_NO_WARNINGS", "UNICODE", "_UNICODE", "DNG_SCENE_VIEWER=1"],
        "libs": ["d3d11.lib", "d3d12.lib", "dxgi.lib", "dxguid.lib", "user32.lib", "gdi32.lib", "shell32.lib"],
    },
    {
        "name": "outer_space",
        "path": "outerSpace/prog",
        "type": "Application",
        "includes": [
            "$(ProjectDir)",
            "$(ProjectDir)..\\..\\prog",
            "$(ProjectDir)..\\..\\prog\\dagorInclude",
            "$(ProjectDir)..\\..\\prog\\daNetGame",
            "$(ProjectDir)..\\..\\prog\\daNetGameLibs",
        ],
        "defines": [
            "_CRT_SECURE_NO_WARNINGS",
            "UNICODE",
            "_UNICODE",
            "USE_JOLT_PHYSICS",
            "JPH_DISABLE_CUSTOM_ALLOCATOR",
            "JPH_CROSS_PLATFORM_DETERMINISTIC",
            "JPH_ENABLE_ASSERTS",
            "JPH_DEBUG_RENDERER",
            "JPH_USE_SSE4_1",
            "JPH_USE_SSE4_2",
        ],
        "libs": ["d3d11.lib", "d3d12.lib", "dxgi.lib", "dxguid.lib", "ws2_32.lib", "winmm.lib", "user32.lib", "gdi32.lib", "shell32.lib"],
    },
]


def xml_escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&apos;")
    )


def write_project(prj: dict, guid: str) -> None:
    rel = Path(prj["name"] + ".vcxproj")
    path = OUT_DIR / rel
    include_dirs = ";".join(prj["includes"] + ["%(AdditionalIncludeDirectories)"])
    defines = ";".join(prj["defines"] + ["%(PreprocessorDefinitions)"])
    libs = ";".join(prj["libs"] + ["%(AdditionalDependencies)"])
    proj_dir_from_vs2019 = Path("..") / prj["path"]
    content = f'''<?xml version="1.0" encoding="utf-8"?>
<Project DefaultTargets="Build" ToolsVersion="16.0" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">
  <ItemGroup Label="ProjectConfigurations">
    <ProjectConfiguration Include="Debug|x64">
      <Configuration>Debug</Configuration>
      <Platform>x64</Platform>
    </ProjectConfiguration>
    <ProjectConfiguration Include="Release|x64">
      <Configuration>Release</Configuration>
      <Platform>x64</Platform>
    </ProjectConfiguration>
  </ItemGroup>
  <PropertyGroup Label="Globals">
    <VCProjectVersion>16.0</VCProjectVersion>
    <ProjectGuid>{guid}</ProjectGuid>
    <Keyword>Win32Proj</Keyword>
    <RootNamespace>{xml_escape(prj['name'])}</RootNamespace>
    <WindowsTargetPlatformVersion>10.0</WindowsTargetPlatformVersion>
  </PropertyGroup>
  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.Default.props" />
  <PropertyGroup Condition="'$(Configuration)|$(Platform)'=='Debug|x64'" Label="Configuration">
    <ConfigurationType>{prj['type']}</ConfigurationType>
    <UseDebugLibraries>true</UseDebugLibraries>
    <PlatformToolset>v142</PlatformToolset>
    <CharacterSet>Unicode</CharacterSet>
  </PropertyGroup>
  <PropertyGroup Condition="'$(Configuration)|$(Platform)'=='Release|x64'" Label="Configuration">
    <ConfigurationType>{prj['type']}</ConfigurationType>
    <UseDebugLibraries>false</UseDebugLibraries>
    <PlatformToolset>v142</PlatformToolset>
    <WholeProgramOptimization>true</WholeProgramOptimization>
    <CharacterSet>Unicode</CharacterSet>
  </PropertyGroup>
  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.props" />
  <ImportGroup Label="ExtensionSettings" />
  <ImportGroup Label="Shared" />
  <ImportGroup Label="PropertySheets" Condition="'$(Configuration)|$(Platform)'=='Debug|x64'">
    <Import Project="$(UserRootDir)\\Microsoft.Cpp.$(Platform).user.props" Condition="exists('$(UserRootDir)\\Microsoft.Cpp.$(Platform).user.props')" Label="LocalAppDataPlatform" />
  </ImportGroup>
  <ImportGroup Label="PropertySheets" Condition="'$(Configuration)|$(Platform)'=='Release|x64'">
    <Import Project="$(UserRootDir)\\Microsoft.Cpp.$(Platform).user.props" Condition="exists('$(UserRootDir)\\Microsoft.Cpp.$(Platform).user.props')" Label="LocalAppDataPlatform" />
  </ImportGroup>
  <PropertyGroup Label="UserMacros" />
  <PropertyGroup>
    <ProjectSourceRoot>{xml_escape(str(proj_dir_from_vs2019).replace('/', '\\'))}</ProjectSourceRoot>
  </PropertyGroup>
  <PropertyGroup Condition="'$(Configuration)|$(Platform)'=='Debug|x64'">
    <OutDir>$(ProjectSourceRoot)\\..\\game\\</OutDir>
    <IntDir>$(ProjectSourceRoot)\\..\\_build\\$(ProjectName)\\$(Configuration)\\</IntDir>
    <TargetName>{xml_escape(prj['name'])}</TargetName>
  </PropertyGroup>
  <PropertyGroup Condition="'$(Configuration)|$(Platform)'=='Release|x64'">
    <OutDir>$(ProjectSourceRoot)\\..\\game\\</OutDir>
    <IntDir>$(ProjectSourceRoot)\\..\\_build\\$(ProjectName)\\$(Configuration)\\</IntDir>
    <TargetName>{xml_escape(prj['name'])}</TargetName>
  </PropertyGroup>
  <ItemDefinitionGroup Condition="'$(Configuration)|$(Platform)'=='Debug|x64'">
    <ClCompile>
      <WarningLevel>Level4</WarningLevel>
      <TreatWarningAsError>false</TreatWarningAsError>
      <SDLCheck>true</SDLCheck>
      <LanguageStandard>stdcpp17</LanguageStandard>
      <AdditionalIncludeDirectories>{xml_escape(include_dirs)}</AdditionalIncludeDirectories>
      <PreprocessorDefinitions>{xml_escape(defines)}</PreprocessorDefinitions>
      <ConformanceMode>true</ConformanceMode>
      <MultiProcessorCompilation>true</MultiProcessorCompilation>
      <DebugInformationFormat>ProgramDatabase</DebugInformationFormat>
    </ClCompile>
    <Link>
      <SubSystem>Windows</SubSystem>
      <GenerateDebugInformation>true</GenerateDebugInformation>
      <AdditionalDependencies>{xml_escape(libs)}</AdditionalDependencies>
    </Link>
  </ItemDefinitionGroup>
  <ItemDefinitionGroup Condition="'$(Configuration)|$(Platform)'=='Release|x64'">
    <ClCompile>
      <WarningLevel>Level4</WarningLevel>
      <TreatWarningAsError>false</TreatWarningAsError>
      <SDLCheck>true</SDLCheck>
      <LanguageStandard>stdcpp17</LanguageStandard>
      <AdditionalIncludeDirectories>{xml_escape(include_dirs)}</AdditionalIncludeDirectories>
      <PreprocessorDefinitions>{xml_escape(defines)};NDEBUG</PreprocessorDefinitions>
      <ConformanceMode>true</ConformanceMode>
      <MultiProcessorCompilation>true</MultiProcessorCompilation>
      <FunctionLevelLinking>true</FunctionLevelLinking>
      <IntrinsicFunctions>true</IntrinsicFunctions>
      <Optimization>MaxSpeed</Optimization>
    </ClCompile>
    <Link>
      <SubSystem>Windows</SubSystem>
      <EnableCOMDATFolding>true</EnableCOMDATFolding>
      <OptimizeReferences>true</OptimizeReferences>
      <GenerateDebugInformation>true</GenerateDebugInformation>
      <AdditionalDependencies>{xml_escape(libs)}</AdditionalDependencies>
    </Link>
  </ItemDefinitionGroup>
  <ItemGroup>
    <ClCompile Include="$(ProjectSourceRoot)\\**\\*.cpp" />
    <ClCompile Include="$(ProjectSourceRoot)\\**\\*.cc" />
    <ClCompile Include="$(ProjectSourceRoot)\\**\\*.c" />
  </ItemGroup>
  <ItemGroup>
    <ClInclude Include="$(ProjectSourceRoot)\\**\\*.h" />
    <ClInclude Include="$(ProjectSourceRoot)\\**\\*.hpp" />
    <ClInclude Include="$(ProjectSourceRoot)\\**\\*.inl" />
  </ItemGroup>
  <Import Project="$(VCTargetsPath)\\Microsoft.Cpp.targets" />
  <ImportGroup Label="ExtensionTargets" />
</Project>
'''
    path.write_text(content, encoding="utf-8")


def write_solution(project_guids: dict[str, str]) -> None:
    sln = OUT_DIR / "DagorEngine_VS2019.sln"
    lines = [
        "Microsoft Visual Studio Solution File, Format Version 12.00",
        "# Visual Studio Version 16",
        "VisualStudioVersion = 16.0.31112.23",
        "MinimumVisualStudioVersion = 10.0.40219.1",
    ]
    for prj in PROJECTS:
        guid = project_guids[prj["name"]]
        lines.append(
            f'Project("{{8BC9CEB8-8B4A-11D0-8D11-00A0C91BC942}}") = "{prj["name"]}", "{prj["name"]}.vcxproj", "{guid}"'
        )
        lines.append("EndProject")

    lines.extend(
        [
            "Global",
            "\tGlobalSection(SolutionConfigurationPlatforms) = preSolution",
            "\t\tDebug|x64 = Debug|x64",
            "\t\tRelease|x64 = Release|x64",
            "\tEndGlobalSection",
            "\tGlobalSection(ProjectConfigurationPlatforms) = postSolution",
        ]
    )
    for guid in project_guids.values():
        lines.extend(
            [
                f"\t\t{guid}.Debug|x64.ActiveCfg = Debug|x64",
                f"\t\t{guid}.Debug|x64.Build.0 = Debug|x64",
                f"\t\t{guid}.Release|x64.ActiveCfg = Release|x64",
                f"\t\t{guid}.Release|x64.Build.0 = Release|x64",
            ]
        )
    lines.extend(
        [
            "\tEndGlobalSection",
            "\tGlobalSection(SolutionProperties) = preSolution",
            "\t\tHideSolutionNode = FALSE",
            "\tEndGlobalSection",
            "EndGlobal",
            "",
        ]
    )
    sln.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    guids = {prj["name"]: "{" + str(uuid.uuid4()).upper() + "}" for prj in PROJECTS}
    for prj in PROJECTS:
        write_project(prj, guids[prj["name"]])
    write_solution(guids)


if __name__ == "__main__":
    main()
