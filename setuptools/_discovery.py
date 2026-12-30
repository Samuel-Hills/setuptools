import functools
import operator

import packaging.requirements


# from coherent.build.discovery
def _extras_from_markers(markers):
    extras = set()
    for marker in markers:
        if isinstance(marker, list):
            extras.update(_extras_from_markers(marker))
        elif (
            isinstance(marker, tuple)
            and len(marker) == 3
            and marker[0].value == 'extra'
            and marker[1].value == '=='
        ):
            extras.add(marker[2].value)
    return extras


def extras_from_dep(dep):
    marker = packaging.requirements.Requirement(dep).marker
    return _extras_from_markers(getattr(marker, '_markers', ()))


def extras_from_deps(deps):
    """
    >>> extras_from_deps(['requests'])
    set()
    >>> extras_from_deps(['pytest; extra == "test"'])
    {'test'}
    >>> sorted(extras_from_deps([
    ...     'requests',
    ...     'pytest; extra == "test"',
    ...     'pytest-cov; extra == "test"',
    ...     'sphinx; extra=="doc"']))
    ['doc', 'test']
    """
    return functools.reduce(operator.or_, map(extras_from_dep, deps), set())
