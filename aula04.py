import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib
matplotlib.use('Tkagg')
import matplotlib.pyplot as plt
#universo
temp =ctrl.Antecedent(np.arange(16,37,1),'temperatura')
ar =ctrl.Consequent(np.arange(16,26,1),'arcondicionado')
#funções de pertinência
temp['baixa']=fuzz.trimf(temp.universe,[0,16,20])
temp['ideal']=fuzz.trimf(temp.universe,[20,23,26])
temp['alto']=fuzz.trimf(temp.universe,[26,37,37])

ar ['fraco']= fuzz.trimf(ar.universe,[24,26,26])
ar ['medio']= fuzz.trimf(ar.universe,[17,23,23])
ar ['turbo']= fuzz.trimf(ar.universe,[0,16,16])

#regras
r1 = ctrl.Rule(temp['baixa'],ar['fraco'])
r2 = ctrl.Rule(temp['ideal'],ar['medio'])
r3 = ctrl.Rule(temp['alto'],ar['turbo'])

#sistema
system = ctrl.ControlSystem([r1,r2,r3])
sim =ctrl.ControlSystemSimulation(system)
#saída ar
plt.figure()
plt.plot(ar.universe,ar['fraco'].mf, label ='fraco')
plt.plot(ar.universe,ar['medio'].mf, label ='medio')
plt.plot(ar.universe,ar['turbo'].mf, label ='turbo')
plt.title('Função de Pertinência - Ar')
plt.xlabel("%")
plt.ylabel("f")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

#teste
sim.input['temperatura']=23
sim.compute()
print("Saída arcondicionado", sim.output['arcondicionado'])
ar.view(sim=sim)
plt.show()