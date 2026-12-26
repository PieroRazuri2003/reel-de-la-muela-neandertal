import sherpa_onnx as s,soundfile as sf,numpy as np,glob,sys
from scipy.signal import resample_poly
eng,part,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sorted(sum([glob.glob(g) for g in sys.argv[4:]],[]))[part::N]
if eng=='n':
    d='m/nemo/sherpa-onnx-nemo-fast-conformer-ctc-es-1424-int8'; r=s.OfflineRecognizer.from_nemo_ctc(model=d+'/model.int8.onnx',tokens=d+'/tokens.txt',num_threads=1)
else:
    d='m/whisper/sherpa-onnx-whisper-small/small-'; r=s.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='es',num_threads=1)
for f in fs:
    a,sr=sf.read(f,dtype='float32'); a=a if a.ndim==1 else a.mean(1)
    st=r.create_stream(); st.accept_waveform(16000,resample_poly(a,160,441 if sr==44100 else 480).astype('float32')); r.decode_stream(st)
    print(f"{f.split('/')[-1][:-4]} {len(a)/sr:.2f} {eng}: {st.result.text.strip()}",flush=True)
