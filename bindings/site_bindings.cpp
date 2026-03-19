//============================================================================
//    Apothesis: A kinetic Monte Carlo (KMC) code for deposition processes.
//    Python bindings - Layer 1: Raw pybind11 wrappers
//
//    This file exposes the C++ Site class to Python via pybind11.
//    It provides a direct, thin mapping of the C++ API without
//    adding any Pythonic convenience. The Pythonic layer (Layer 2)
//    is built on top of this in pure Python (see apothesis/site.py).
//============================================================================

#include <pybind11/pybind11.h>
#include <pybind11/stl.h>

#include "site.h"

namespace py = pybind11;
using namespace SurfaceTiles;

PYBIND11_MODULE(_apothesis_core, m) {
    m.doc() = "Apothesis C++ core bindings (Layer 1)";

    py::class_<Site>(m, "Site")
        // Construction
        .def(py::init<>())

        // ID
        .def("getID", &Site::getID)
        .def("setID", &Site::setID, py::arg("id"))

        // Height
        .def("getHeight", &Site::getHeight)
        .def("setHeight", &Site::setHeight, py::arg("h"))
        .def("increaseHeight", &Site::increaseHeight, py::arg("i"))
        .def("decreaseHeight", &Site::decreaseHeight, py::arg("i"))

        // Label (species)
        .def("getLabel", &Site::getLabel)
        .def("setLabel", &Site::setLabel, py::arg("formula"))
        .def("getBelowLabel", &Site::getBelowLabel)
        .def("setBelowLabel", &Site::setBelowLabel, py::arg("formula"))

        // Occupation
        .def("isOccupied", &Site::isOccupied)
        .def("setOccupied", &Site::setOccupied, py::arg("occupied"))

        // Neighbors
        .def("getNeighs", &Site::getNeighs)
        .def("setNeigh", &Site::setNeigh, py::arg("s"))
        .def("getNeighsNum", &Site::getNeighsNum)
        .def("setNeighsNum", &Site::setNeighsNum, py::arg("n"))

        // Step info
        .def("isLowerStep", &Site::isLowerStep)
        .def("setLowerStep", &Site::setLowerStep, py::arg("b"))
        .def("isHigherStep", &Site::isHigherStep)
        .def("setHigherStep", &Site::setHigherStep, py::arg("b"));
}
