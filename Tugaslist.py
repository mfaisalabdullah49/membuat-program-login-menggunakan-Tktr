#list

orang_berlibur = ["Wiliam", "Kate", "Anderson", "Jame", "Mandy"]
print("orang yang ingin berlibur : {}".format(orang_berlibur))
orang_berlibur.append ("Jones")
print("orang baru yang ingin ikut berlibur : {}".format(orang_berlibur))
orang_berlibur[2]= "Grace"
print("Anderson tidak ikut di ganti Grace : {}".format(orang_berlibur))
member = "Thomson" in orang_berlibur
print(member)
sorted(orang_berlibur, reverse=True)
print(orang_berlibur)
for name in orang_berlibur:
    print(name)
orang_berlibur.clear()
print(orang_berlibur)