import sys; sys.path.insert(0,'/home/user/analysts/luke-scratch'); import lk
def S(unit,rng,subs,level="passage"): return {"unit":unit,"level":level,"range":rng,"subjects":subs}
SUBJ=[
S("Luke.S34","19.28–21.38",["the entry to Jerusalem as king","the lament over the city","the temple cleansed and claimed","teaching in the temple","the leaders' challenges answered","the fall of the temple and Jerusalem foretold","the coming of the Son of Man","watching and praying"],"section"),
S("Luke.S38","22.1–23.56",["the plot and the betrayal","the last Passover","the farewell at table","the prayer on the Mount of Olives","the arrest","Peter's denial","the trials before the council, Pilate and Herod","the crucifixion","the death","the burial"],"section"),
S("Luke","1.1–24.53",["the purpose of the account: certainty","the births of John and Jesus","John's preaching","the baptism and temptation","the ministry in Galilee","who Jesus is","the journey to Jerusalem","teaching on discipleship, prayer, wealth and readiness","the lost sought and saved","the entry to Jerusalem and the temple","the passion","the resurrection","the Scriptures fulfilled","the mission to all nations"],"book")
]
