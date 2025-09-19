import json,os
MATCHES_PATH=os.path.join(os.path.dirname(__file__),'matches.json')
def parse_score(score):
	if isinstance(score,list):s1=str(score[0])if len(score)>0 else'0';s2=str(score[1])if len(score)>1 else'0'
	elif isinstance(score,str):parts=score.split(':');s1=parts[0].strip()if len(parts)>0 else'0';s2=parts[1].strip()if len(parts)>1 else'0'
	else:s1,s2='0','0'
	try:g1=int(s1)if s1.isdigit()else 0
	except Exception:g1=0
	try:g2=int(s2)if s2.isdigit()else 0
	except Exception:g2=0
	return g1,g2
def prompt_goals(team_name,num_goals):
	goals=[]
	if num_goals==0:print(f"No goals to enter for {team_name}.");return goals
	for i in range(num_goals):
		line=input(f"{team_name} goal {i+1}/{num_goals} (scorer, minute, own_goal[y/n], penalty[y/n]): ").strip()
		if not line:scorer,minute,own_goal,penalty=None,None,None,None
		else:
			parts=[p.strip()for p in line.split(',')];scorer=parts[0].strip()if len(parts)>0 and parts[0].strip()else None;minute=int(parts[1].strip())if len(parts)>1 and parts[1].strip()else None;own_goal=None;penalty=None
			if len(parts)>2:own_goal=None if parts[2].strip()==''else parts[2].strip().lower()=='y'
			if len(parts)>3:penalty=None if parts[3].strip()==''else parts[3].strip().lower()=='y'
		goals.append({'scorer':scorer,'minute':minute,'own_goal':own_goal,'penalty':penalty})
	return goals
def has_null_goal(goals):
	for team_goals in goals.values():
		for goal in team_goals:
			if any(v is None for v in goal.values()):return True
	return False
def main():
	with open(MATCHES_PATH,'r',encoding='utf-8')as f:matches=json.load(f)
	ask_null=input('Do you want to input data for goals that have any null value? (y/n): ').strip().lower();fill_nulls=ask_null=='y';updated=False
	for(idx,match)in enumerate(matches):
		goals=match.get('goals',{});team_names=list(goals.keys())
		if len(team_names)==2:
			team1_name,team2_name=team_names;empty_goals=goals.get(team1_name,[])==[]and goals.get(team2_name,[])==[];null_goals=fill_nulls and has_null_goal(goals)
			if empty_goals or null_goals:
				year=match.get('date','')[:4];opponent=match.get('opponent',team2_name);score=match.get('score','');print(f"\n{year} | {opponent} | {score}");goals[team1_name]=prompt_goals(team1_name,parse_score(score)[0]);goals[team2_name]=prompt_goals(team2_name,parse_score(score)[1]);match['goals']=goals;updated=True
				with open(MATCHES_PATH,'w',encoding='utf-8')as f:json.dump(matches,f,indent=2,ensure_ascii=False)
				print('Saved match data.\n')
	if updated:print('\nUpdated matches.json with entered goal data.')
	else:print('No matches with empty goals found.')
if __name__=='__main__':main()