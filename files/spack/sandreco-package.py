# Copyright 2013-2023 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

# ----------------------------------------------------------------------------
# If you submit this package back to Spack as a pull request,
# please first remove this boilerplate and all FIXME comments.
#
# This is a template package file for Spack.  We've put "FIXME"
# next to all the things you'll want to change. Once you've handled
# them, you can save this file and test your package like this:
#
#     spack install sandreco
#
# You can edit this file again by typing:
#
#     spack edit sandreco
#
# See the Spack documentation for more information on packaging.
# ----------------------------------------------------------------------------

from spack.package import *


class Sandreco(CMakePackage):
    """FIXME: Put a proper description of your package here."""

    # FIXME: Add a proper url for your package's homepage here.
    homepage = "https://github.com/DUNE/sandreco"
    git = "https://github.com/DUNE/sandreco.git"
    url = "https://github.com/DUNE/sandreco/archive/refs/tags/v01_00_00.tar.gz"

    # FIXME: Add a list of GitHub accounts to
    # notify when the package is updated.
    maintainers("mt82")

    # FIXME: Add the SPDX identifier of the project's license below.
    # See https://spdx.org/licenses/ for a list.
    license("UNKNOWN")

    version("01_00_00", sha256="b62ac2b8b8f0ef82c82dc2a7b695be6ee64a870276d5851ab060521b4ff1acab")

    # FIXME: Add dependencies if required.
    depends_on("root@6.28.12")
    depends_on("edepsim@3.2.0")
