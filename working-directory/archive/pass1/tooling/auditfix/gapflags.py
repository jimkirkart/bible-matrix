exec(open('/tmp/fix3/correct.py').read())
AUD='Source-gap repair'
def sf(i,t,r):
    old=(E[i].get('flag') or {}).get('reason');E[i]['flag']={'reason':t};log(i,f'Revised the uncertainty flag (was: "{old}"; now: "{t}").',r)
sf('Wis.3.4a',"The Swete source text lacked Wis 3:5-17 and had joined 3:4a to 3:17b; the Greek of 3:4-17 is now supplied from Brenton's Septuagint (1851, public domain). This entry was analysed before those verses were available and is to be re-read in the next pass.","The missing Greek was supplied from another public-domain edition.")
sf('Bel.1.33a',"The Swete source text broke off mid-verse at 1:36 and lacked 1:37-42; the Greek is now completed from Brenton's Septuagint (1851, public domain). Verses 37-42 are not yet analysed and are to be read in the next pass.","As for Wis.3.4a.")
save();print('ok')
