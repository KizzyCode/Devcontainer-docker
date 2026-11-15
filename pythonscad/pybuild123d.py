# Derived from https://github.com/pythonscad/pythonscad/blob/v1.1.2/libraries/python/pybuild123d.py @4654908

from build123d import *
from pythonscad import *
from functools import wraps
from typing import Callable as _Callable, ParamSpec as _ParamSpec
from build123d import BuildPart as _BuildPart
from openscad import Openscad as _Openscad

_P = _ParamSpec("_P")

def build123d(obj: _Callable[_P, _BuildPart]) -> _Callable[_P, _Openscad]:
    @wraps(obj)
    def wrapTheFunction(*args: _P.args, **kwargs: _P.kwargs) -> _Openscad:
        result = obj(*args, **kwargs)
        tsl = result.part.tessellate(tolerance=.001)
        points = [list(vector) for vector in tsl[0]]
        faces = [list(face[::-1]) for face in tsl[1]]
        return polyhedron(points, faces)
    return wrapTheFunction
