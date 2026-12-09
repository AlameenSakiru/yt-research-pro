import sys, json, subprocess, vosk
audio, model_dir, out = sys.argv[1:4]
vosk.SetLogLevel(-1)
rec = vosk.KaldiRecognizer(vosk.Model(model_dir), 16000); rec.SetWords(True)
p = subprocess.Popen(['ffmpeg','-loglevel','quiet','-i',audio,'-ar','16000','-ac','1','-f','s16le','-'], stdout=subprocess.PIPE)
words = []
while True:
    data = p.stdout.read(8000)
    if not data: break
    if rec.AcceptWaveform(data):
        words += json.loads(rec.Result()).get('result', [])
words += json.loads(rec.FinalResult()).get('result', [])
json.dump(words, open(out, 'w'))
print(len(words), 'words, last ends', words[-1]['end'])
