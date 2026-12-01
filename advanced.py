import json, pathlib, random
P=pathlib.Path(__file__).parent

def extend(exams, TYPES):
 for i in range(28):
  ps=[]
  for j,old in enumerate(exams[i]['passages']):
   p=dict(old); p['id']=old['id']+'advanced'; p['title']=old['topic']+': evidence, interpretation and judgement'; a=p['paragraphs']; qs=[]; rng=random.Random(9000+i*3+j)
   def q(t, prompt, ans, loc, en, es, ex1, ex2, opts=None):
    d=dict(type=t,prompt=prompt,answer=ans,paragraph=loc,evidence=a['ABCDEFG'.index(loc)] if loc in 'ABCDEFG' else '',en=en,es=es,examples=[ex1,ex2]);
    if opts: d['options']=list(opts); rng.shuffle(d['options'])
    qs.append(d)
   tri=['TRUE','FALSE','NOT GIVEN']; yn=['YES','NO','NOT GIVEN']
   q('TFNG','The observations omitted from the final calculation remained available for an investigation with a different purpose.','TRUE','B','Exclusion from the calculation is not equivalent to destruction: the archive made a separate study possible.','Omitir datos del cálculo no equivale a destruirlos: quedaron archivados para otro estudio.','The excluded records were retained for later analysis.','A dataset can be omitted from one estimate without being lost.',tri)
   q('TFNG','The comparison sites underwent the intervention after the initial baseline was recorded.','FALSE','B','The comparison sites retained existing arrangements throughout; the proposed sequence contradicts this.','Los sitios de comparación conservaron sus condiciones durante todo el estudio; la secuencia propuesta contradice el texto.','Control groups may retain standard procedures.','Throughout means during the entire period.',tri)
   q('TFNG','The adjustment-period observations were subsequently analysed by the same researchers who designed the trial.','NOT GIVEN','—','The text says the observations were archived for a separate inquiry but does not identify its investigators or confirm it occurred.','Se archivaron para otra investigación, pero no se identifica a sus investigadores ni se confirma que se realizara.','Records were retained for a future study; its authors are unknown.','An intended investigation is not proof that it happened.',tri)
   q('YNNG','The writer considers the reproducibility of a measurement insufficient, by itself, to establish its relevance to the public.','YES','A','The author distinguishes repeatability from capturing outcomes that matter.','El autor distingue reproducibilidad de relevancia para los afectados.','A consistent metric can omit important outcomes.','Reliability alone does not establish relevance.',yn)
   q('YNNG','The author regards a reversal in a sensitivity analysis as grounds for rejecting the intervention itself.','NO','E','The author distinguishes a fragile recommendation from an invalid intervention.','El autor distingue una recomendación frágil de una intervención inválida.','A weak business case does not prove that a technology fails.','A decision can be sensitive to assumptions even when the method works.',yn)
   q('YNNG','The writer favours using randomly selected citizens rather than elected representatives in consultation.','NOT GIVEN','—','Consultation is recommended, but its membership or selection procedure is not specified.','Se recomienda consultar, pero no se especifica quién participa ni cómo se selecciona.','Public consultation may take several forms.','A recommendation to consult does not specify a sampling method.',yn)
   opts=['A distinction between two forms of evidential adequacy','A retrospective defence of the comparison sites','A forecast of the costs of widespread adoption','A proposal to substitute local testimony for measurements']
   q('MC','What is the principal function of paragraph C?',opts[0],'C','The paragraph separates dependable measurement from valid causal attribution. The distractors import related ideas or overstate the scope.','El párrafo separa la fiabilidad de la medición de la atribución causal. Los distractores introducen temas cercanos o exageran el alcance.','A reliable instrument need not identify the cause of a change.','An accurate observation can support an invalid inference.',opts)
   opts=['An early disadvantage may diminish as experience accumulates.','Early disadvantages generally outweigh any later benefit.','Close supervision is unnecessary once an intervention succeeds.','A familiar method should be preferred regardless of its performance.']
   q('MC','Which implication follows from the discussion of implementation in paragraph D?',opts[0],'D','The passage says a cumbersome procedure may become easier with experience; it does not guarantee improvement.','El texto indica que un procedimiento engorroso puede facilitarse con experiencia; no garantiza una mejora.','Initially slow work may become efficient with practice.','A temporary obstacle should not be treated as a permanent defect.',opts)
   heads=['The shortcomings of a narrow yardstick','A methodological decision with a possible drawback','Reliable observations and uncertain attribution','The importance of practical feasibility','Safeguards against selective interpretation','Averages and the concealment of inequality','Maintaining the possibility of reversal','A case for abandoning empirical evidence','The universal superiority of established methods']
   target=(i+j)%7
   q('HEAD',f'Choose the most appropriate heading for paragraph {"ABCDEFG"[target]}.',heads[target],'ABCDEFG'[target],'The heading captures the paragraph as a whole rather than an example or an unsupported conclusion.','El encabezado resume el párrafo completo, no un ejemplo ni una conclusión sin respaldo.','A paragraph about who bears costs concerns distribution.','A paragraph about testing assumptions concerns robustness.',heads)
   q('INFO','Which paragraph refers to a practice that could prevent evaluators from changing their criteria in response to the findings?','E','E','Publishing assumptions before observations prevents retrospective redefinition of success.','Publicar los supuestos antes de observar resultados dificulta redefinir el éxito retrospectivamente.','Preregistering a hypothesis limits retrospective changes.','Criteria established in advance reduce selective interpretation.',list('ABCDEFG'))
   opts=['the independent review panel','the methodological team','the authors of the final recommendation',p['risk'] and exams[i]['passages'][j]['questions'][10]['answer']]
   # stable distinct feature labels, based on passage rather than answer position
   opts=['the independent review panel','the methodological team','the authors of the final recommendation','the intervention’s advocates']
   q('FEATURE','Which group resisted attributing the preliminary improvement to the intervention?','the methodological team','C','The methodological team questioned attribution because other factors might explain the effect.','El equipo metodológico cuestionó la atribución porque otros factores podrían explicar el efecto.','The team resisted an unsupported causal claim.','Alternative explanations must be considered.',opts)
   opts=['may conceal a burden concentrated among a minority.','eliminates the need to consider individual outcomes.','establishes the fairness of an intervention.','must be replaced by consultation in every evaluation.']
   q('ENDING','An improvement in the aggregate indicator ...',opts[0],'F','The average can improve while a small subset bears disproportionate costs.','El promedio puede mejorar mientras un grupo pequeño soporta costos desproporcionados.','An average can conceal unequal outcomes.','A rising mean does not establish that everyone benefits.',opts)
   forms=['SUMMARY','NOTE','TABLE','SENTENCE','SHORT','FLOW']
   t=forms[(i+j)%len(forms)]
   prompts={'SUMMARY':'The authors suggest combining technical assessment with ___ to consider the distribution of benefits.','NOTE':'Distributional evaluation — recommended additional activity: ___','TABLE':'Evaluation component | Additional activity recommended by the authors: ___','SENTENCE':'The authors recommend ___ alongside technical evaluation.','SHORT':'What activity do the authors recommend alongside technical evaluation?','FLOW':'Technical evaluation → add ___ → consider acceptable distribution'}
   q(t,prompts[t],'consultation','F','Consultation is the exact word used; it complements rather than replaces measurement.','Consultation es la palabra exacta; complementa la medición en lugar de sustituirla.','Consultation can reveal concerns hidden by aggregate data.','The committee recommended consultation alongside technical assessment.')
   if j==2:
    opts=['The evidential threshold should depend on the scale of the proposed decision.','A successful trial creates an obligation to implement the method everywhere.','A decision is legitimate only when all uncertainty has been eliminated.','Revision should be avoided because it signals indecision.']
    q('MC','Which principle best synthesises paragraphs E and G?',opts[0],'G','A recommendation can be fragile (E), and the final paragraph explicitly distinguishes a monitored trial from unrestricted expansion (G).','Una recomendación puede ser frágil (E), y el párrafo G distingue una prueba vigilada de una expansión sin restricciones.','A limited pilot may require less evidence than full deployment.','A larger commitment may demand stronger evidence.',opts)
   p['questions']=qs; ps.append(p)
  exams.append(dict(id=57+i,title=f'Band 8–9 Challenge {i+1:02d}',year=2020+i//4,passages=ps))
 return exams

if __name__=='__main__':
 raw=(P/'bank.js').read_text(); x,y=raw.split(';\nwindow.TYPES=',1); exams=json.loads(x.removeprefix('window.BANK='))[:56]; types=json.loads(y.rstrip(';'))
 # Correct an inherited ambiguous item: lack of automatic superiority does not establish inferiority.
 for e in exams[28:56]:
  for p in e['passages']:
   q=p['questions'][0]; q.update(prompt='The extension dismisses the alternative as unsuitable for comparison.',answer='FALSE',en='The extension explicitly retains the alternative as a potential comparator.',es='La extensión conserva explícitamente la alternativa como posible comparador.')
 exams=extend(exams,types)
 (P/'bank.js').write_text('window.BANK='+json.dumps(exams,ensure_ascii=False)+';\nwindow.TYPES='+json.dumps(types,ensure_ascii=False)+';',encoding='utf-8')
 print(len(exams),sum(len(p['questions']) for e in exams for p in e['passages']))
