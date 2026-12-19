# Balatro Tracker

This repository tracks the text strings in the game [*Balatro*][balatro-website].

## Data

Data was downloaded:
- with the [`DepotDownloader`][depot-downloader-github] tool,
- for the [depot][balatro-depots] with the *Windows* configuration,
- using the [previously seen manifests][balatro-manifests] for the *public* branch.

> [!TIP]
> Refer to [this script][depot-downloader-script] to loop over several manifests.

## Sorting

Data can be sorted with the command-lines:
```sh
python format_lua.py --sort --language en-us 
python format_lua.py --sort -l fr
```
Alternatively, filenames can be directly specified:
```sh
python format_lua.py --sort -i localization/fr.lua -o out.lua
```
Either `--language` or `--input` is required.

## Diffing

Two versions of a language file can be compared with the command-line:
```sh
python diff_lua.py old/en-us.lua localization/en-us.lua
```
It reports the keys which were added, removed, or changed between the old and the new file.

## Post-processing

Data was then:
- filtered so that only the text strings for English and French were kept,
- formatted with [StyLua][stylua-github].

> [!NOTE]
> If a commit name is a number, then:
> - this number is the `ManifestID`,
> - the purpose of the commit is simply to update the text string data.

## Development

The `src` package provides the building blocks used by the scripts:
- `conversions.py`: convert between the raw Lua text and a Python dictionary, with [`big-slpp`][big-slpp-pypi],
- `constants.py`: shared constants, such as the keys requiring manual fixes,
- `fixes.py`: normalize the encoded Lua text, e.g. unquote keys which are valid Lua identifiers and rewrite empty tables, while preserving string values,
- `disk.py`: load and save text files,
- `utils.py`: sort nested dictionaries and flatten nested structures.

The test suite can be run with:
```sh
pip install -r requirements-dev.txt
python -m pytest
```

## References

- An [improved translation][github-community-fr] to French was suggested by the community.

<!-- Definitions -->

[balatro-website]: <https://www.playbalatro.com/>
[big-slpp-pypi]: <https://pypi.org/project/big-slpp/>
[depot-downloader-github]: <https://github.com/SteamRE/DepotDownloader>
[balatro-depots]: <https://steamdb.info/app/2379780/depots/>
[balatro-manifests]: <https://steamdb.info/depot/2379781/manifests/>
[depot-downloader-script]: <https://github.com/SteamRE/DepotDownloader/discussions/215#discussioncomment-830258>
[github-community-fr]: <https://github.com/FrBmt-BIGetNouf/balatro-french-translations>
[stylua-github]: <https://github.com/JohnnyMorganz/StyLua>
