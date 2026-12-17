
import subprocess
import re
import statistics
import matplotlib.pyplot as plt

N = 50_000_000

PROJECT = "./"
PROJECT = subprocess.os.path.expanduser(PROJECT)

COMMANDS_COMPPILE = [
    {
        "phase": "clean_release",
        "lang": "C",
        "command": [
            "/usr/bin/time", "-v",
            "make", "-C", f"{PROJECT}/02_bench_c",
            "clean", "release"
        ],
    },
    {
        "phase": "clean",
        "lang": "Rust",
        "command": [
            "cargo", "clean", "-p", "bench_rust",
            "--manifest-path", f"{PROJECT}/Cargo.toml"
        ],
    },
    {
        "phase": "build_release",
        "lang": "Rust",
        "command": [
            "/usr/bin/time", "-v",
            "cargo", "build", "-p", "bench_rust",
            "--release",
            "--manifest-path", f"{PROJECT}/Cargo.toml"
        ],
    },
]


COMMANDS_EXEC = [
        {
        "phase": "benchmark",
        "lang": "C",
        "command": [
            "/usr/bin/time", "-v",
            "/tmp/bench-tr/bench_c_release", str(N)
        ],
    },
    {
        "phase": "benchmark",
        "lang": "Rust",
        "command": [
            "/usr/bin/time", "-v",
            "/tmp/cargo-target-tr/release/bench_rust", str(N)
        ],
    },
]


def parse_time(output):

    def extract(pattern, cast=float):
        match = re.search(pattern, output, re.MULTILINE)
        return cast(match.group(1)) if match else None

    def parse_wall_time(value):
        if value is None:
            return None

        parts = value.split(":")
        parts = [float(p) for p in parts]

        if len(parts) == 3:
            return parts[0] * 3600 + parts[1] * 60 + parts[2]

        elif len(parts) == 2:
            return parts[0] * 60 + parts[1]

        return parts[0]

    wall_raw = extract(
        r"Elapsed \(wall clock\) time.*?:\s*([\d:.]+)",
        str
    )

    return {
        "wall_sec": parse_wall_time(wall_raw),
        "user_sec": extract(
            r"User time \(seconds\):\s*([\d.]+)"
        ),
        "sys_sec": extract(
            r"System time \(seconds\):\s*([\d.]+)"
        ),
        "max_rss_kb": extract(
            r"Maximum resident set size \(kbytes\):\s*(\d+)",
            int
        ),
    }


results = []

for i,command_info in enumerate(COMMANDS_COMPPILE + COMMANDS_EXEC*5,1):
    print(f"\nExécution : {command_info['phase']} / {command_info['lang']}")

    result = subprocess.run(
        command_info["command"],
        capture_output=True,
        text=True,
        check=False,
    )

    # GNU time écrit ses statistiques sur stderr.
    metrics = parse_time(result.stderr)

    row = {
        "phase": command_info["phase"],
        "lang": command_info["lang"],
        "n": N if command_info["phase"] == "benchmark" else None,
        "run": i,
        **metrics,
    }
    if row["phase"] != "clean":
        results.append(row)

    if result.returncode != 0:
        print(f"ERREUR (code {result.returncode})")
        print(result.stderr)
    else:
        print("OK")

    if result.stdout:
        print(result.stdout)


print(results)


# Métriques à afficher
metriques = {
    "wall_sec": {
        "titre": "Temps réel (Wall clock)",
        "ylabel": "Temps (secondes)",
        "couleur": "steelblue"
    },
    "user_sec": {
        "titre": "Temps CPU utilisateur",
        "ylabel": "Temps (secondes)",
        "couleur": "seagreen"
    },
    "sys_sec": {
        "titre": "Temps CPU système",
        "ylabel": "Temps (secondes)",
        "couleur": "darkorange"
    },
    "max_rss_kb": {
        "titre": "Mémoire maximale utilisée",
        "ylabel": "Mémoire (Ko)",
        "couleur": "mediumpurple"
    },
    "compile_sec": {
    "titre": "Temps de compilation / build",
    "ylabel": "Temps (secondes)",
    "couleur": "crimson"
}
}

categories = ["C", "Rust"]

for metrique, config in metriques.items():

    moyennes = []
    ecarts_types = []

    for lang in categories:

        # Sélection de la phase selon la métrique
        if metrique == "compile_sec":
            phase = "clean_release" if lang == "C" else "build_release"
        else:
            phase = "benchmark"

        valeurs = [
            r["wall_sec"] if metrique == "compile_sec" else r[metrique]
            for r in results
            if r["phase"] == phase
            and r["lang"] == lang
            and (r["wall_sec"] if metrique == "compile_sec" else r[metrique]) is not None
        ]

        if valeurs:
            moyennes.append(statistics.mean(valeurs))
            ecarts_types.append(
                statistics.stdev(valeurs) if len(valeurs) > 1 else 0
            )
        else:
            moyennes.append(0)
            ecarts_types.append(0)

    plt.figure(figsize=(7, 5))

    plt.bar(
        categories,
        moyennes,
        yerr=ecarts_types,
        capsize=8,
        color=config["couleur"],
        width=0.5,
        edgecolor="black"
    )

    plt.title(config["titre"] + " : C vs Rust")
    plt.xlabel("Langage")
    plt.ylabel(config["ylabel"])

    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()