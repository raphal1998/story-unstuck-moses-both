# Save Garage - Copyright (C) 2026 NotHGM - GNU GPL v3 with the additional terms in NOTICE; see LICENSE.
"""Story fix "Another lost Moses vehicle job won't reopen" ('mosesAnyCar'), shown by storyfixes.py. Experimental.

moseslost.py reopens the Yosemite job, the one tried on a PS5. This offers the same edits for whichever of Moses' other
six jobs the save itself shows as lost, with the same conditions (one failed job, the other six over, the list still
open). NOT TESTED on a console for any of those six. The entry only appears when the save shows one.
"""
import featurelib as fl
import moseslist as ML
import moseslost

KEY = 'mosesAnyCar'
NAME = 'Another lost Moses vehicle job won’t reopen'
JOBS = tuple(j for j in ML.JOBS if j != moseslost.JOB)


def _lost(s):
    """The lost job among the other six, or None."""
    return next((j for j in JOBS if moseslost._look(s, j) == 'stuck'), None)


def read_fix(s):
    """This fix's entry of storyfixes.read(), or None when the save shows nothing for it."""
    job = _lost(s)
    if job is None:
        return None
    return {'key': KEY, 'name': NAME, 'state': 'stuck', 'canFix': True, 'status': 'experimental',
            'objective': fl.hexid(job)}


def apply(b):
    """-> (new bytes, log). Reopens the lost job; 'fix_not_applicable' when the save shows none."""
    s = fl.Save(b)
    job = _lost(s)
    if job is None:
        raise fl.FeatureError('fix_not_applicable', detail='unknown')
    out = moseslost._reopen(b, s, job)
    return out, [dict(moseslost._log(job)[0], fix=KEY, name=NAME, label='Story fix: ' + NAME)]
