
remote := "origin"
branch := "2026"

# make git and pyproject tag and push to remote git repo.
tag tag remote=remote branch=branch:
    #!/usr/bin/env bash

    # exit if any commands return a non 0 exit code (-e)
    # exit on undefined variable (-u)
    # return the exit first code that fails in a pipeline (-o pipefail)
    set -euxo pipefail
    git push {{ remote }} {{ branch }}

# execute the tests
test:
    #!/usr/bin/env bash
    set -euo pipefail

    poetry run pytest -v