cmake_minimum_required(VERSION 3.15)
project(apothesis_python_bindings)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Fetch pybind11
include(FetchContent)
FetchContent_Declare(
    pybind11
    GIT_REPOSITORY https://github.com/pybind/pybind11.git
    GIT_TAG        v2.13.6
)
FetchContent_MakeAvailable(pybind11)

# Apothesis source root
set(APOTHESIS_SRC ${CMAKE_CURRENT_SOURCE_DIR}/../src)

# Apothesis sources required to compile Site (transitive dependencies)
set(APOTHESIS_SOURCES
    ${APOTHESIS_SRC}/apothesis.cpp
    ${APOTHESIS_SRC}/properties.cpp
    ${APOTHESIS_SRC}/IO/io.cpp
    ${APOTHESIS_SRC}/IO/reader.cpp
    ${APOTHESIS_SRC}/IO/xyz_reader.cpp
    ${APOTHESIS_SRC}/IO/cml_reader.cpp
    ${APOTHESIS_SRC}/lattice/lattice.cpp
    ${APOTHESIS_SRC}/lattice/site.cpp
    ${APOTHESIS_SRC}/lattice/SimpleCubic.cpp
    ${APOTHESIS_SRC}/lattice/FCC.cpp
    ${APOTHESIS_SRC}/lattice/HCP.cpp
    ${APOTHESIS_SRC}/lattice/diamond.cpp
    ${APOTHESIS_SRC}/processes/process.cpp
    ${APOTHESIS_SRC}/processes/abstract_process.cpp
    ${APOTHESIS_SRC}/processes/factory_process.cpp
    ${APOTHESIS_SRC}/processes/adsorption.cpp
    ${APOTHESIS_SRC}/processes/adsorption_types.cpp
    ${APOTHESIS_SRC}/processes/adsorption_rules.cpp
    ${APOTHESIS_SRC}/processes/adsorption_perform.cpp
    ${APOTHESIS_SRC}/processes/desorption.cpp
    ${APOTHESIS_SRC}/processes/desorption_types.cpp
    ${APOTHESIS_SRC}/processes/desorption_rules.cpp
    ${APOTHESIS_SRC}/processes/desorption_perform.cpp
    ${APOTHESIS_SRC}/processes/diffusion.cpp
    ${APOTHESIS_SRC}/processes/diffusion_types.cpp
    ${APOTHESIS_SRC}/processes/diffusion_rules.cpp
    ${APOTHESIS_SRC}/processes/diffusion_perform.cpp
    ${APOTHESIS_SRC}/processes/reaction.cpp
    ${APOTHESIS_SRC}/processes/parameters.cpp
    ${APOTHESIS_SRC}/error/errorhandler.cpp
    ${APOTHESIS_SRC}/extLibs/random_generator.cpp
    ${APOTHESIS_SRC}/extLibs/mersenne.cpp
)

# Layer 1: Raw pybind11 module exposing C++ Site class
pybind11_add_module(_apothesis_core
    site_bindings.cpp
    ${APOTHESIS_SOURCES}
)

target_include_directories(_apothesis_core PRIVATE
    ${APOTHESIS_SRC}
    ${APOTHESIS_SRC}/lattice
    ${APOTHESIS_SRC}/processes
    ${APOTHESIS_SRC}/IO
    ${APOTHESIS_SRC}/error
    ${APOTHESIS_SRC}/extLibs
    ${APOTHESIS_SRC}/species
)
