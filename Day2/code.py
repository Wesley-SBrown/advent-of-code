program = """
obovrbrrorbybvborbybobrrbyoryyorbboyrybyyryvbyvoryyboyrbrvoobyrbroryoyobvvyooybbyvorvryvroororoooobbyvyryvboryyvbyvvorrbbryobooovvvyrvbobryyvbrobrrybbryrovbvoorooyrrborbrobrrbyvrryyrooborvrvrvrrrbryroybbrybyorbvyrrrybybrroyborryoyrboobbyybbyyvooryrrbvvborybyrororovyvvroyboybvovovvbrvvvoybbrrryoryrbyrbroboyorboyvvyrvbrvyrorryoovyrbrrobrrooobybbbbbbyoyorryrrovbyybbbyroobbyryroorvbvrrbboyyyrvbobybvybyyrrorbyyyyboyyybvryvoobvybovobrrrovbovrvoyrvvbyobbyorbbrybbyryyvovobororyrvyrrroyyvbyyorrrrrbyyryyoovvrrovobovoyyrobboyobybvryybyybyrbovooyyvrrrbrrybooybrvyyoryyoroyybvyvorvvbyyoyvovbbyrvbovrbyvoyrvbvvooyoryyrrbbbyobovrvvyoyrrbyyrvvbybvyobovbyyvorobrybbrorrbbbrvorvoyyybryrrrrbrobyyyrbbryvvobbbvybvvbrrbbrrrorrvyrbbrrbrrrbvbvbrbbbyvrorvoyovroyyryyvbbyybvoyybbyrobyobrbvbyybyyryrvbyrbrbrbyorybyyorryybrrbrbvyyvbbvyybvyoobyrvbovborbbyoybrrvyyvbyvrborvrbbbryvyryyoyvrvyrvyyrrybrorovovbvvvobooyvrvbyyoyrybrrobbvybvvvbryobboyrbrbyoyvvvboybrbrbbobybyyrbroyvbyvovrvbvbooovovbryobovrrryoryrybrybbvrvyrbvybrbrobobbyovrbbrrbbbryyorrbbvbyyorvvrrbbbborbovvrovvorooorro
"""

test = "vrvbvg"
pattern = "roygbv"

# Part 1

prev = 0
total = 0

for c in program.strip():
    pos = pattern.find(c)
    if pos == prev:
        total += 6
    elif pos < prev:
        total += 6 - (prev - pos)
        prev = pos
    else:
        total += pos - prev
        prev = pos
print(total)

# Part 2
new = ''
pattern2 = "roygbv"
curr = pattern2[0]
while pattern2:
    if curr in program:
        new += curr * program.count(curr)

    pos = pattern2.find(curr)
    pattern2 = pattern2.replace(curr, "", 1)

    if not pattern2:
        break

    next_pos = (pos - 1) % len(pattern2)
    curr = pattern2[next_pos]
    
print(new)


prev = 0
total = 0

for c in new.strip():
    pos = pattern.find(c)
    if pos == prev:
        total += 6
    elif pos < prev:
        total += 6 - (prev - pos)
        prev = pos
    else:
        total += pos - prev
        prev = pos
print(total)
