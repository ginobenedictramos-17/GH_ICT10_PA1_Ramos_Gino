from pyscript import display

com_arts = {'Yciar', 'Shino', 'Mikee', 'Gino', 'Alejandro'}
soc_sci = {'Gino', 'Alejandro', 'Aisha', 'Miguel', 'Eli'}

display(com_arts, target='output')
display(soc_sci, target='output')

display(com_arts.union(soc_sci), target='output') 
display(com_arts.intersection(soc_sci), target='output')
display(com_arts & soc_sci, target='output')
display(com_arts <= soc_sci, target='output') #subset
display(com_arts < soc_sci, target='output') #proper subset
display(com_arts >= soc_sci, target='output')#superset
display(com_arts > soc_sci, target='output')#proper superset