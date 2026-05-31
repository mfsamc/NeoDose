import graphviz

dot = graphviz.Digraph('ShortStatureAlgorithm', format='png')
dot.attr(rankdir='TB', size='8.27,11.69!', ratio='fill', dpi='300', fontname='Helvetica', bgcolor='#ffffff')
dot.attr('node', shape='box', style='filled,rounded', color='#1a365d', fillcolor='#e2e8f0', fontname='Helvetica', fontsize='12', margin='0.3', penwidth='1.5')
dot.attr('edge', color='#2b6cb0', fontname='Helvetica', fontsize='11', penwidth='2')

# Define nodes with plain text labels to avoid HTML syntax errors
dot.node('Title', 'Diagnosis of Short Stature\nAlgorithm for Pediatric Residents', shape='plaintext', style='')

dot.node('Start', 'Child with Short Stature\nHeight < 3rd percentile or < -2 SD for age/sex', fillcolor='#bee3f8')

dot.node('HPE', '1. History & Physical Examination\n• Birth weight/length & gestational age (SGA?)\n• Parental heights (Calculate Mid-Parental Target Height)\n• Pubertal staging (Tanner) & dysmorphic features\n• Past medical history, medications (steroids), nutrition', fillcolor='#ebf8ff')

dot.node('Dysmorphic', 'Dysmorphic Features / Syndromic?', shape='diamond', style='filled', fillcolor='#fefcbf')

dot.node('Syndromes', 'Genetic / Syndromic\n• Turner Syndrome (Girls: do Karyotype)\n• Noonan, Prader-Willi, Russell-Silver, Down\n• Refer to Genetics', fillcolor='#fed7d7')

dot.node('Proportions', '2. Assess Body Proportions\nUpper/Lower Segment Ratio & Arm Span', shape='diamond', style='filled', fillcolor='#fefcbf')

dot.node('Disproportionate', 'Disproportionate\n• Short limbs (Achondroplasia, Hypochondroplasia)\n• Short trunk (Spondyloepiphyseal dysplasia)\n• Rickets\nWorkup: Skeletal survey', fillcolor='#fed7d7')

dot.node('Proportionate', 'Proportionate')

dot.node('GV', '3. Assess Growth Velocity (GV)\nCompare multiple height measurements over 6+ months', shape='diamond', style='filled', fillcolor='#fefcbf')

dot.node('NormalGV', 'Normal / Sustained GV\n(Parallel to growth curve)')

dot.node('LowGV', 'Low / Decelerating GV\n(< 5 cm/yr or dropping across percentiles)')

dot.node('BoneAge', '4. Assess Bone Age (BA)\nLeft hand/wrist X-ray')

dot.node('FSS', 'Familial Short Stature (FSS)\n• BA = Chronological Age (CA)\n• Normal onset of puberty\n• Low Target Height (short parents)\n• Final height: short, but appropriate for family', fillcolor='#c6f6d5')

dot.node('CDGP', 'Constitutional Delay of Growth & Puberty\n• BA < Chronological Age (CA)\n• Delayed puberty\n• Normal Target Height\n• Family history of late bloomers', fillcolor='#c6f6d5')

dot.node('WeightHeight', '5. Assess Weight vs. Height', shape='diamond', style='filled', fillcolor='#fefcbf')

dot.node('WeightAffected', 'Weight impaired MORE than Height\n(Decreased Wt-for-Ht / thinness)')

dot.node('HeightAffected', 'Height impaired MORE than Weight\n(Normal or Increased Wt-for-Ht / chubby)')

dot.node('Systemic', 'Systemic / Chronic Illness / Malnutrition\n• Inadequate caloric intake\n• GI: Celiac disease, IBD\n• Chronic Renal, Cardiac, or Pulmonary Disease\n• Chronic infections / Immunodeficiency\n• Psychosocial Deprivation\nWorkup: CBC, CMP, ESR/CRP, Celiac screen, UA', fillcolor='#feebc8')

dot.node('Endocrine', 'Endocrine Workup')

dot.node('Labs', 'Endocrine Screening\n• TSH, free T4\n• IGF-1, IGFBP-3\n• Karyotype (ALL girls, to rule out Turner)\n• Cortisol (if Cushingoid features)')

dot.node('EndocrineDx', 'Hypothyroidism (High TSH, Low fT4)\nGH Deficiency (Low IGF-1 - do GH Stim Test)\nCushing Syndrome (High Cortisol)\nTurner Syndrome (Abnormal Karyotype)', fillcolor='#e9d8fd')

dot.node('ISS', 'Idiopathic Short Stature (ISS)\n• Normal history, physical, and labs\n• Diagnosis of exclusion\n• Consider Endocrinology referral', fillcolor='#e2e8f0')

# Edges
dot.edge('Title', 'Start', style='invis')
dot.edge('Start', 'HPE')
dot.edge('HPE', 'Dysmorphic')
dot.edge('Dysmorphic', 'Syndromes', label=' Yes ')
dot.edge('Dysmorphic', 'Proportions', label=' No ')

dot.edge('Proportions', 'Disproportionate', label=' Abnormal ')
dot.edge('Proportions', 'Proportionate', label=' Normal ')

dot.edge('Proportionate', 'GV')
dot.edge('GV', 'NormalGV')
dot.edge('GV', 'LowGV')

dot.edge('NormalGV', 'BoneAge')
dot.edge('BoneAge', 'FSS', label=' BA = CA ')
dot.edge('BoneAge', 'CDGP', label=' BA < CA ')

dot.edge('LowGV', 'WeightHeight')
dot.edge('WeightHeight', 'WeightAffected')
dot.edge('WeightHeight', 'HeightAffected')

dot.edge('WeightAffected', 'Systemic')
dot.edge('HeightAffected', 'Endocrine')

dot.edge('Endocrine', 'Labs')
dot.edge('Labs', 'EndocrineDx', label=' Abnormal ')
dot.edge('Labs', 'ISS', label=' Normal ')

dot.render('short_stature_flowchart_v3', cleanup=True)
