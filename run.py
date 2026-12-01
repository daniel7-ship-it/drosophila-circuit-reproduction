"""Exploratory reduced JON -> aBN1 LIF model; not a published replication."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parent

def simulate(group,rate,seed=11,dt=.1,ablate=False,gain=1.,*,return_spike_times=False):
 if group not in ("neu_JON_CE","neu_JON_F") or not np.isfinite([rate,dt,gain]).all() or rate<0 or dt<=0 or dt>1 or gain<0: raise ValueError("invalid simulation arguments")
 g=json.loads((ROOT/"data/neurons.json").read_text());ids=g["neu_JON_CE"]+g["neu_JON_F"]+[g["id_aBN1"]];index={n:i for i,n in enumerate(ids)};n=len(ids)
 edges=pd.read_csv(ROOT/"data/edges.csv");w=np.zeros((n,n))
 for e in edges.itertuples(): w[index[e.Postsynaptic_ID],index[e.Presynaptic_ID]]+=e._7*.275*gain
 if ablate:w[:]=0
 driven=np.array([index[i] for i in g[group]]);rng=np.random.default_rng(seed);v=np.full(n,-52.);conduct=np.zeros(n);until=np.zeros(n);delay=round(1.8/dt);queue=np.zeros((delay+1,n));spikes=[];trace=[]
 a=np.exp(-dt/20);b=np.exp(-dt/5);coupling=(b-a)/(1-20/5)
 for step in range(round(1000/dt)):
  t=step*dt;ready=t>=until;v[ready]=-52+(v[ready]+52)*a+conduct[ready]*coupling;conduct[ready]*=b
  conduct+=queue[step%len(queue)];queue[step%len(queue)]=0
  events=rng.random(len(driven))<rate*dt/1000;v[driven[events]]+=68.75
  fired=np.flatnonzero((v>-45)&ready)
  if len(fired):
   queue[(step+delay)%len(queue)]+=w[:,fired].sum(axis=1);v[fired]=-52;conduct[fired]=0;until[fired]=t+2.2;until[driven]=t
   spikes.extend((t,int(i)) for i in fired)
  trace.append(v[-1])
 output_times = [t for t, i in spikes if i == n-1]
 return (output_times if return_spike_times else len(output_times)), np.asarray(trace)

def main():
 protocol=json.loads((ROOT/"protocol.json").read_text());rows=[]
 for group in ["neu_JON_CE","neu_JON_F"]:
  for rate in protocol["rates_hz"]:
   for seed in protocol["seeds"]:
    count,_=simulate(group,rate,seed);rows.append(dict(group=group,rate_hz=rate,seed=seed,output_hz=count))
 out=ROOT/"results";out.mkdir(exist_ok=True);pd.DataFrame(rows).to_csv(out/"rates.csv",index=False)
 fig,axes=plt.subplots(1,2,figsize=(10,4))
 for group in ["neu_JON_CE","neu_JON_F"]:
  d=pd.DataFrame(rows);d=d[d.group==group].groupby("rate_hz").output_hz.agg(["mean","std"]);axes[0].errorbar(d.index,d["mean"],yerr=d["std"],label=group)
 _,v=simulate("neu_JON_CE",100);axes[1].plot(np.arange(len(v))*.1,v);axes[1].set(xlabel="Time (ms)",ylabel="aBN1 voltage (mV)")
 axes[0].set(xlabel="Input rate (Hz)",ylabel="aBN1 output (Hz)",title="Reduced circuit: exploratory");axes[0].legend();fig.tight_layout();fig.savefig(out/"demo.png");plt.close(fig)
 controls={"no_stimulus_hz":simulate("neu_JON_CE",0)[0],"all_edges_ablated_hz":simulate("neu_JON_CE",220,ablate=True)[0],"half_dt_hz":simulate("neu_JON_CE",100,dt=.05)[0],"half_gain_hz":simulate("neu_JON_CE",100,gain=.5)[0]};(out/"controls.json").write_text(json.dumps(controls,indent=2));print(controls)
if __name__=="__main__":main()
