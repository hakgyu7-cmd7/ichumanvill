import json
R=json.load(open('../3_그림/refs.json'))
STYLE=("Anime style, Korean webtoon and modern Japanese anime look, clean lineart, cel shading, dynamic action animation, 16:9. "
"The clip starts instantly in the middle of the action: no fade-in, no black frames, no title. "
"No subtitles, no captions, no on-screen text, no logos. No blood. Every face and mouth is always visible. "
"All dialogue is spoken in Korean, clearly, lips synced; nobody else speaks.")
DESC={
'mujin':"Mujin, the Heavenly Demon, 45-year-old man, waist-long black hair tied high, black robe with red trim, long black sword; deep commanding voice",
'orthodox':"Baek, 60-year-old swordsman leader with white hair, long white beard, sky-blue robe with a blue cloud emblem; old stern voice. His three followers (men 30-50, white robes with the same blue cloud emblem, silver swords) never speak",
'kael':"Kael, 19-year-old young man, thin, messy dark brown hair, worn grey academy uniform with frayed sleeves, light-brown wooden practice sword; young male voice, calm, cold and confident",
'leon':"Leon, 19-year-old blond noble student, slicked-back golden hair, white uniform with gold trim, white staff with a red gem; young arrogant male voice",
'leonf':"Leon's two friends (19, white uniforms with gold trim, plain white staffs, one black-haired, one red-haired) never speak",
'lina':"Lina, 19-year-old young woman, brown bob hair, green eyes, grey academy uniform with green ribbon and grey skirt; bright young female voice",
'magnus':"Instructor Magnus, 55-year-old man, short grey hair and grey beard, dark navy long robe; deep gravelly voice",
'cedric':"Cedric, 22-year-old top student, long silver hair tied low, cold blue eyes, black uniform with silver trim, short black cape, golden gloves, no sword; smooth cold young male voice",
}
LOC={'cliff':"Location: a rocky cliff edge above a sea of mist at sunset, East Asian martial arts world.",
'arena':"Location: a round stone dueling arena of a western fantasy magic academy, daytime, tiered stone seats full of about twenty laughing students in white and grey uniforms (all adults).",
'corridor':"Location: a stone dormitory corridor of the magic academy at night, floating light-orb lamps, a staircase and balcony at the far end.",
'hall':"Location: the grand hall of the magic academy, morning, stained glass windows, a raised stone platform, a balcony full of about thirty students (all adults), a three-meter grey stone golem in the middle."}
SHEET={'mujin':'mujin','orthodox':'orthodox','kael':'kael','leon':'leon','leonf':'leon','lina':'lina','magnus':'magnus_cedric','cedric':'magnus_cedric'}
def clip(ep,loc,who,dur,action):
    sheets=[]
    for w in who:
        s=SHEET[w]
        if s not in sheets: sheets.append(s)
    sheets.append(loc)
    refs=" ".join(f"Image {i+1} is the reference for {k.replace('_',' and ')}." for i,k in enumerate(sheets))
    people="Characters in this clip: "+"; ".join(DESC[w] for w in who)+". Nobody else appears except the people named here."
    if 'magnus' in who and 'cedric' not in who: people+=" Cedric is not in this clip."
    if 'cedric' in who and 'magnus' not in who: people+=" Magnus is not in this clip."
    if 'leon' in who and 'leonf' not in who: people+=" Leon is alone, his friends are not here."
    p=f"{STYLE} {refs} {people} {LOC[loc]} {action}"
    return {"ep":ep,"dur":dur,"refs":[R[s] for s in sheets],"prompt":p}
C=[]
A=C.append
# EP1
A(clip(1,'cliff',['mujin','orthodox'],10,"A blue sword-energy wave flies in and smashes against Mujin's black sword, bursting into sparks. Mujin is pushed back one step onto the very edge of the cliff, misty abyss behind his heels. Baek and his three followers stand in a half circle pointing silver swords at him. Baek shouts: \"천마 무진천! 여기서 끝이다.\""))
A(clip(1,'cliff',['mujin','orthodox'],10,"At the cliff edge Mujin sneers at the four swordsmen: \"넷이서 하나를 쫓아왔나. 정파답군.\" Baek answers, raising his sword: \"마교는 오늘로 사라진다.\""))
A(clip(1,'cliff',['mujin','orthodox'],12,"Mujin lifts his black sword overhead; dark red aura blazes from it like fire and the three followers step back. Mujin says: \"본좌의 목을 원하면, 직접 와라.\" The three followers charge at once. Mujin swings once sideways: a huge red crescent of sword energy knocks all three silver swords out of their hands; the swords spin into the sky and stab into the rocks, and the three men are pushed back onto their knees."))
A(clip(1,'cliff',['mujin','orthodox'],13,"Mujin says coldly: \"이것이 정파의 검인가. 가볍구나.\" Baek says: \"검으로는 못 이기지. 그렇다면.\" The three followers pull their swords out of the rocks and stand beside Baek. Baek nods. All four slash downward together: four blue sword-energy waves hit the rock under Mujin's feet, not Mujin, and the whole cliff edge crumbles."))
A(clip(1,'cliff',['mujin','orthodox'],12,"Mujin falls with the broken rocks into the mist, still gripping his sword, glaring up and shouting: \"이… 비겁한 놈들…!\" At the top, Baek looks down from the edge, the blue cloud emblem on his chest glowing: \"다시는 올라오지 마라.\" Mujin keeps falling through clouds, and his body and sword break apart into glowing red light fragments."))
A(clip(1,'arena',['kael','leon'],12,"A fireball from Leon's red-gem staff explodes on the stone floor right next to Kael; the blast rolls Kael across the floor onto his face; the students in the seats laugh. A wooden practice sword lies by Kael's hand. Leon says: \"일어나, 카엘. 아직 안 끝났어.\" Kael's eyes snap open, his brown eyes flash red for an instant, he pants: \"헉… 헉… 여긴… 어디냐.\""))
A(clip(1,'arena',['kael','leon','lina'],12,"Leon mocks Kael, who is on the floor: \"머리라도 맞았냐? 마력 0짜리 주제에.\" In the front row of the seats Lina jumps up and shouts: \"레온, 그만해! 카엘은 마법을 못 쓰잖아!\" Leon grins: \"그러니까 오늘 퇴교시키자는 거지.\""))
A(clip(1,'arena',['kael','leon'],12,"Kael slowly sits up and looks down at his own thin, young hands. Kael mutters: \"이 손… 본좌의 손이 아니군.\" Then: \"카엘… 마력 0… 퇴교라.\" Leon raises his staff high; from the red gem a fireball as big as a wagon wheel swells up; the students murmur."))
A(clip(1,'arena',['kael','lina'],14,"Lina shouts from the front row: \"카엘! 지난달에도 레온한테 당하고 한 번도 맞선 적 없잖아. 그냥 항복해!\" Kael, still sitting, repeats quietly: \"한 번도… 맞선 적이 없다고.\" He gives a low laugh and says: \"이 몸의 주인은 참 많이도 참았군.\""))
A(clip(1,'arena',['kael','leon'],12,"Leon, holding the huge fireball above his staff: \"이번엔 진짜다. 피해 봐, 카엘.\" Kael picks up the wooden practice sword with his right hand and slowly stands up. Leon laughs: \"목검? 마법학원에서 목검이라고?\" The students hold their bellies laughing. Leon hurls the giant fireball at Kael."))
A(clip(1,'arena',['kael','leon'],12,"Kael brings the wooden sword straight down once. A thin red line slices through the giant fireball; it splits into two halves that fly past both sides of Kael and explode against the stone wall behind him, cracking the bricks. The arena goes silent, students frozen with open mouths. Leon gasps: \"…말도 안 돼.\" Then he screams: \"뭐 해! 다 같이 쳐!\""))
A(clip(1,'arena',['kael','leon','leonf'],12,"Leon's two friends in the front row raise their staffs: one fires an ice spear, the other a wind blade, from both sides at once. Kael spins in place swinging the wooden sword horizontally; a red circle of light draws around him; the ice spear shatters into sparkling dust and the wind blade scatters. Leon fires three fireballs in a row; Kael walks forward cutting each one apart into sparks."))
A(clip(1,'arena',['kael','leon','magnus'],11,"Kael stands right in front of Leon and taps the red gem of Leon's staff with the tip of the wooden sword; the gem cracks and its light dies; Leon drops the staff and falls on his backside. Kael says: \"불장난은 끝났나.\" Instructor Magnus strides in through the arena gate to the center and booms: \"거기까지!\""))
A(clip(1,'arena',['kael','magnus'],15,"All students stand silent. Magnus stops in front of Kael: \"카엘 하르트. 마법 대련에서 검을 썼군.\" Kael: \"마법으로 덤빈 건 저쪽이다.\" Magnus: \"규칙은 규칙이다. 30일 뒤 왕국 대련제가 열린다.\" Magnus, louder: \"거기서 우승 못 하면, 퇴교다.\""))
A(clip(1,'arena',['kael','leon','lina'],14,"Leon gets up from the floor sneering: \"하하, 끝났네, 카엘.\" Lina runs down the seat steps to Kael's side: \"카엘, 어떡해. 30일밖에 없어.\" Kael rests the wooden sword on his right shoulder, his eyes glowing red: \"30일이면 충분하다. 마법? 필요 없다.\""))
A(clip(1,'arena',['kael','magnus'],11,"Kael, wooden sword on his shoulder, red eyes, says: \"본좌는 검 하나로 충분하다.\" Magnus frowns, leans in close and stares into Kael's red eyes: \"너… 정말 카엘이냐?\" Kael's lips slowly curl into a smile."))
# EP2
A(clip(2,'arena',['kael','magnus'],11,"Magnus pushes his face right up to Kael's, glaring into his glowing red eyes, students holding their breath: \"대답해라. 너, 정말 카엘이냐?\" Kael answers calmly: \"카엘 하르트. 오늘부터 조금 달라졌을 뿐이다.\""))
A(clip(2,'arena',['kael','leon','magnus'],11,"Magnus stares a long moment, then turns away: \"30일이다. 잊지 마라.\" He walks out through the gate. Leon picks up his staff with the cracked red gem and glares at Kael: \"오늘 밤 기숙사에서 보자, 마력 0.\""))
A(clip(2,'corridor',['kael','lina'],12,"Kael's mattress, clothes and books are thrown all over the corridor floor in front of his wide-open door. Kael walks in holding the wooden sword and stops. Lina is picking up scattered books into her arms: \"또 레온이야. 네가 대련에서 이겨서 화난 거야.\" Kael: \"또라니. 이런 일이 자주 있었나.\""))
A(clip(2,'corridor',['kael','lina'],15,"Lina, holding books: \"1년 내내. 넌 한 번도 화를 안 냈어. 그냥 웃으면서 주워 담았지.\" Kael takes one book from her hands: \"바보 같은 놈. 이 몸으로 1년이나 참았군.\" Lina looks at him puzzled: \"카엘… 너 오늘 좀 이상해.\""))
A(clip(2,'corridor',['kael','leon','leonf'],13,"Leon and his two friends walk down the corridor toward Kael; the gem on Leon's staff is still cracked. Leon: \"짐 싸는 거 도와주러 왔다. 어차피 30일 뒤면 나갈 거잖아.\" Kael: \"네 지팡이부터 고치는 게 어떠냐.\" Leon, furious: \"이 자식이! 가둬!\""))
A(clip(2,'corridor',['kael','leon','leonf','lina'],13,"Leon and his two friends raise their staffs together; three blue light beams build a translucent blue dome around Kael, trapping him; Lina is pushed outside the dome. Lina shouts: \"레온! 결계 안은 숨이 막혀! 당장 풀어!\" Leon laughs: \"마력 0이 결계를 어떻게 깨겠어. 밤새 거기 있어라.\""))
A(clip(2,'corridor',['kael','leon','leonf'],13,"Inside the blue dome Kael lays his palm on the barrier wall and slowly walks around once, eyes glowing red: \"세 놈이 엮은 결계라. 이음매가 셋이군.\" He jabs the tip of his wooden sword at one point; cracks spread over the dome like lightning; the dome shatters like glass and the shards turn into light dust; Leon's two friends fall back on the floor."))
A(clip(2,'corridor',['kael','leon','leonf','lina'],13,"Leon, frozen with his staff: \"결계를… 목검으로?\" Kael walks up and taps Leon's forehead with the tip of the wooden sword: \"짐은 네가 다시 들여놔라.\" Gritting his teeth, Leon hugs the mattress and drags it into Kael's room; his two friends pick up the clothes and books and follow; Lina covers her mouth, holding back laughter."))
A(clip(2,'corridor',['kael','leon','cedric'],10,"Slow clapping echoes from the balcony at the top of the stairs: Cedric leans on the railing looking down. Leon, startled: \"세, 세드릭 형님!\" Cedric, cold and amused: \"레온. 마력 0한테 두 번이나 졌군.\""))
A(clip(2,'corridor',['kael','lina','cedric'],12,"Lina presses close to Kael and whispers: \"세드릭 아르덴. 학원 수석이야. 대련제 우승 후보.\" On the balcony Cedric points at Kael with a golden-gloved finger: \"재밌네. 그런데 마법학원에 검은 필요 없지.\""))
A(clip(2,'corridor',['kael','cedric'],9,"Cedric on the balcony says: \"대련제 명단에서 저 이름은 지워.\" Below, Kael rests the wooden sword on his shoulder and looks up at Cedric, his eyes glowing red, silent."))
# EP3
A(clip(3,'corridor',['kael','cedric'],10,"Kael strikes the end of the stone stair railing with his wooden sword; the stone splits and a crack races up the staircase and stops right under Cedric's feet on the balcony. Kael says: \"지울 수 있으면 지워 봐라.\""))
A(clip(3,'corridor',['kael','lina','cedric'],15,"Cedric looks down at the crack under his feet and smiles: \"좋아. 대련제 전에 퇴교 심사부터 받게 해 주지. 내일 아침이다.\" He swirls his black cape and walks away. Lina grabs Kael's sleeve: \"퇴교 심사는 떨어지면 그 자리에서 쫓겨나!\" Kael: \"그럼 떨어지지 않으면 되겠군.\""))
A(clip(3,'hall',['kael','magnus','cedric'],13,"Magnus stands on the raised platform; Cedric sits in a chair beside it with legs crossed. Kael walks into the center of the hall holding the wooden sword. Magnus: \"카엘 하르트. 퇴교 심사를 시작한다.\" Magnus points at the stone golem: \"조건은 하나. 저 돌 골렘을 쓰러뜨려라.\""))
A(clip(3,'hall',['kael','leon','lina','cedric'],15,"Leon steps out from behind the golem holding a new staff with a shining new red gem: \"골렘은 내가 움직인다. 이번엔 장난 아니야.\" Lina shouts from the balcony: \"교관님! 레온이 조종하는 건 반칙이에요!\" Cedric, seated, smirks: \"실전에선 적이 봐주지 않지. 시작해.\""))
A(clip(3,'hall',['kael','leon'],13,"Leon swings his staff; the stone golem's eyes glow red and it slams a giant fist into the floor where Kael stood; stone chips fly; Kael side-steps one pace. Leon raises the staff high; a tornado of fire erupts from the floor and surrounds Kael; the students on the balcony scream and lean back. Leon: \"불 속에서 골렘한테 맞아 봐라!\""))
A(clip(3,'hall',['kael'],12,"Inside the roaring fire tornado Kael closes his eyes and slowly raises the wooden sword: \"불길에도 결이 있다.\" He swings once diagonally; the fire tornado splits vertically and scatters to both sides; Kael walks out through the gap, not even his clothes burned."))
A(clip(3,'hall',['kael'],13,"The stone golem brings both fists down; Kael runs up its arm and lands on top of its head: \"돌덩이는 돌덩이답게.\" He drives the wooden sword straight down into the top of the golem's head; a red line splits the golem's body from top to bottom; the golem breaks into two halves that fall to both sides; the hall floor shakes."))
A(clip(3,'hall',['kael','leon','magnus'],12,"Kael jumps down from the broken golem and lands in front of Leon; he taps Leon's new staff lightly with the wooden sword and the staff snaps in two. Leon cries: \"내 지팡이… 또…!\" The hall goes silent. Magnus, on the platform: \"퇴교 심사, 통과.\""))
A(clip(3,'hall',['kael','lina','cedric'],13,"The students on the balcony murmur, then some start clapping. Lina throws both hands up: \"카엘! 통과야!\" Cedric slowly rises from his chair, walks down from the platform and stops in front of Kael: \"골렘을 반으로라. 마력도 없이.\""))
A(clip(3,'hall',['kael','cedric'],14,"Cedric pulls off his right golden glove and throws it at Kael's feet; it lands on the stone floor. Cedric: \"대련제 본선에서 내가 직접 상대해 주지.\" Cedric: \"줍는 순간, 결투 승낙이다.\" The whole hall holds its breath. Kael slowly bends down and reaches his hand toward the glove."))
for i,c in enumerate(C): c['index']=i+1
json.dump(C,open('plan.json','w'),ensure_ascii=False,indent=1)
print(len(C),sum(c['dur'] for c in C),[sum(c['dur'] for c in C if c['ep']==e) for e in (1,2,3)], max(len(c['prompt']) for c in C))
