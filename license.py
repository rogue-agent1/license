#!/usr/bin/env python3
"""license - Generate open source license files.

Single-file, zero-dependency CLI.
"""

import sys
import argparse
from datetime import datetime

LICENSES = {
    "mit": """MIT License

Copyright (c) {year} {name}

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.""",

    "apache2": """Apache License
Version 2.0, January 2004
http://www.apache.org/licenses/

Copyright {year} {name}

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.""",

    "gpl3": """GNU GENERAL PUBLIC LICENSE
Version 3, 29 June 2007

Copyright (C) {year} {name}

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program. If not, see <https://www.gnu.org/licenses/>.""",

    "bsd2": """BSD 2-Clause License

Copyright (c) {year}, {name}

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES ARISING OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
POSSIBILITY OF SUCH DAMAGE.""",

    "unlicense": """This is free and unencumbered software released into the public domain.

Anyone is free to copy, modify, publish, use, compile, sell, or distribute
this software, either in source code form or as a compiled binary, for any
purpose, commercial or non-commercial, and by any means.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR
OTHER LIABILITY ARISING FROM THE SOFTWARE.""",
}


def cmd_generate(args):
    key = args.license.lower()
    if key not in LICENSES:
        print(f"  Unknown: {key}. Available: {', '.join(sorted(LICENSES))}")
        return 1
    text = LICENSES[key].format(year=args.year or datetime.now().year, name=args.name or "Author")
    if args.output:
        with open(args.output, "w") as f:
            f.write(text + "\n")
        print(f"  Written to {args.output}")
    else:
        print(text)


def cmd_list(args):
    for key in sorted(LICENSES):
        first = LICENSES[key].strip().split("\n")[0]
        print(f"  {key:12s}  {first}")


def main():
    p = argparse.ArgumentParser(prog="license", description="Generate license files")
    sub = p.add_subparsers(dest="cmd")
    s = sub.add_parser("generate", aliases=["gen", "g"], help="Generate license")
    s.add_argument("license", choices=list(LICENSES))
    s.add_argument("-n", "--name", default="Author"); s.add_argument("-y", "--year", type=int)
    s.add_argument("-o", "--output", default="LICENSE")
    s = sub.add_parser("list", aliases=["ls"], help="List licenses")
    args = p.parse_args()
    if not args.cmd: p.print_help(); return 1
    cmds = {"generate": cmd_generate, "gen": cmd_generate, "g": cmd_generate, "list": cmd_list, "ls": cmd_list}
    return cmds[args.cmd](args) or 0


if __name__ == "__main__":
    sys.exit(main())
