import json
# Constants from upstream Lune piano.c; estimates exclude room and bridge.
modes=125664
keys=88
model=keys*128*4+5*keys*20+modes*24
poles=modes*8
expiry=modes//4*4
voice=13*4+512*16
print(json.dumps({"model_bytes":model,"pole_bytes":poles,"expiry_bytes":expiry,"bank_bytes":model+poles+expiry,"voice_bytes_estimate_before_alignment":voice,"original_112_voice_bytes_estimate":112*voice,"modal_updates_per_second_44100":{n:n*512*44100 for n in (1,4,8,16)}},indent=2))
