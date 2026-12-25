import sys,json; sys.path.insert(0,'/home/user/analysts/luke-scratch')
from lk_common import UND
H=json.load(open('/home/user/analysts/luke/working-directory/source/bible/luke/pass3/work/holds.json'))
LINKS=[{"record_kind":"holds","link":"(holds record)","action":"holds",
"holds":H['holds'],
"holds_direction_undetermined":H['holds_direction_undetermined'],
"direction_undetermined_reason":UND+" These links join Luke to Matthew, Mark or John (and are listed here when their substance holds); whether Luke is the later text is not settled by the reference of facts.",
"notes":H['hold_notes'],
"justification":"Every link in this list was read at both ends, the far end in its own context in the other book's text (and, where Pass 2 quoted Greek Old Testament wording, in the Rahlfs LXX of the CCAT library copy). Each holds as Pass 2 recorded it: exact words at both ends, a type that fits, and a justification that the texts bear. The notes record what was checked and any small error of wording in Pass 2's quotation that does not change the link. Links that were corrected, completed or removed are separate records in this file.",
"count":{"holds":len(H['holds']),"holds_direction_undetermined":len(H['holds_direction_undetermined'])}}]
