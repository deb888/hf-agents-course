# Hugging Face AI Agents Course — Unit 1 Complete Study Notes

Unit 1: Introduction to Agents. Certificate: Unit 1-er quiz pass korle Fundamentals certificate pawa jay (quiz-ta tumi nije debe — ekhane kono quiz answer dewa hoyni).

Course link: https://huggingface.co/learn/agents-course/en/unit1/introduction

## 1. Agent ki?

Agent holo emon ekta system jeta ekta AI model use kore, nijer environment-er sathe interact kore, user-er dewa ekta goal complete kore.

Sadharon chatbot sudhu answer dey. Agent alada — se plan kore, kaj kore, result dekhe, abar plan bodle ney.

Alfred-er example diye bhabo: tumi bolle, "Alfred, ekta coffee dao please." Alfred sudhu "haan" bole na. Se age bhabbe — kitchen-e jete hobe, coffee machine use korte hobe, coffee banate hobe, tarpor ene dite hobe. Tarpor se kaj-ta korbe.

Tai agent-er definition: reasoning + planning + action (tool diye) — ei tin-ta mile ekta goal complete kora.

Agency mane: environment-er sathe interact korar khomota. Joto beshi tool ar khomota, toto beshi agency.

Agent-er dui-ta main part:
- **Brain (AI Model)** — ekhane shob thinking hoy. Ki action nebo, seta brain decide kore.
- **Body (Capabilities and Tools)** — agent ki ki korte pare. Jemon manush urte pare na, kintu hatte, dourate, dhorte pare. Agent-o sudhu sei kaj korte pare, jeta tar tool diye possible.

## 2. LLM ki? Brain hishebe LLM

Agent-er brain hishebe beshirbhag somoy thake ekta **LLM (Large Language Model)**.

LLM ki kore? Onek boro text data diye train kora ekta model, jeta manush-er bhasha bujhte ar likhte pare. Etar asol kaj khub simple: ager token-gulo dekhe porer token-ta predict kora. Token mane text-er chhoto tukro — ekta word, ba word-er ekta part hote pare.

LLM beshirbhag Transformer architecture-e banano hoy. Eta autoregressive — mane ekbar ja output dilo, setai porer bar input hishebe jay, evabe ekta ekta kore token likhe jay.

Kintu LLM-er ekta limit ache: se sudhu text jane. Se nije internet-e jete pare na, calculation-e bhul korte pare, ar ajker khobor jane na. Tai agent-er dorkar — LLM-ke tool-er sathe jure dewa, jate se bahirer duniyar sathe kaj korte pare.

So mone rakho: **LLM holo agent-er brain.**

## 3. Messages ar Special Tokens

ChatGPT ba HuggingChat-e tumi message pathao — eta ekta UI abstraction. Asol-e LLM kono conversation mone rakhe na. Proti bar shob message eksathe jure ekta single prompt baniye model-ke dewa hoy, ar model seta puro pore abar.

Ekta message-er dui-ta jinish thake:
- **role** — ke bolche
- **content** — ki bolche

Tin-ta common role:
- **system** — model ke ki rokom behave korte hobe, seta bole. Eta persistent instruction, prottek turn-e kaj kore. Agent-er khetre system message-e aro thake: kon tool gulo ache, action ki format-e likhte hobe, ar Thought-Action-Observation cycle-ta ki bhabe cholbe.
- **user** — tomar question ba instruction.
- **assistant** — model-er reply.

**Special token** mane model-er nijossho marker, jeta diye se bojhe kothay ekta message shuru ba shesh holo, ke bolche, ar response kothay shesh. Prottek model-er special token alada hote pare. Sobcheye important holo **EOS (End Of Sequence)** token — eta diye model bojhe generation ekhane shesh.

**Chat template** holo sei bridge, jeta message list-ta ke ekta nirdishto model-er jonno thik format-e prompt-e bodle dey. Jemon ekta model ChatML format-e `<|im_start|>` / `<|im_end|>` use kore, arekta model alada token use kore. Kintu message list-ta shobar jonno same thake — template sudhu format-ta bodle dey.

Python-e Hugging Face-er `tokenizer.apply_chat_template()` diye message list theke prompt banano jay.

Base model vs Instruct model: Base model sudhu raw text-e next token predict korte train kora. Instruct model-ke instruction follow kora ar chat korar jonno fine-tune kora hoy — tai agent-e instruct model-i use hoy.

## 4. Tool ki?

Tool holo ekta function, jeta LLM use korte pare, kintu LLM nije run kore na. LLM sudhu bole — ei tool-ta chai, ei argument diye. Tarpor agent sei tool-ta run kore, ar result-ta LLM-ke ferot dey.

Ekta tool define korte lage:
- ekta porishkar description (LLM ke bujhate hobe tool-ta ki kore, kokhon use korte hobe)
- input ki ki lagbe
- output ki debe
- ar asol kaj-ta kora ekta callable function

Example: email pathanor tool thakle, agent "manager-ke email pathao" bollei seta korte pare. Kintu tool na thakle, LLM sudhu email-er text likhte pare, pathate pare na.

Tool-er design khub important. Description jodi bhalo na hoy, LLM bhul tool beche nebe, ba bhul argument debe.

Tool-er dui rokom:
- **Read-only tool** — duniya bodlay na, sudhu dekhe. Jemon web search, file pora.
- **Action tool** — duniya bodle dey. Jemon email pathano, file lekha, order dewa.

Mone rakho: **Action ar Tool ek jinish na.** Ekta Action-er jonno onek-gulo Tool use hote pare.

## 5. Think → Act → Observe (Thought-Action-Observation Cycle)

Eta holo agent-er core workflow. Ekta loop, jeta goal complete na howa porjonto cholte thake — programming-er while loop-er moto.

1. **Thought** — LLM decide kore, porer step-e ki kora uchit. Ekhane reasoning ar planning hoy.
2. **Action** — agent tool call kore, thik argument diye.
3. **Observation** — tool-er result dekhe model bhabbe — kaj holo kina, ki notun tothyo pelam, porer step ki hobe.

Tarpor abar Thought theke shuru. Prottek cycle-e notun observation eshe reasoning-ke aro bhalo kore, tai final answer aro thik hoy.

Alfred-er coffee example-e: Thought — coffee banate kitchen-e jete hobe. Action — coffee machine on koro. Observation — coffee ready. Tarpor Thought — ebar ene dite hobe.

Jodi observation-e error dekha jay, agent abar cycle-e dhuke nijer approach thik kore ney.

## 6. Thought-er bhetore: Chain-of-Thought ar ReAct

**Chain-of-Thought (CoT)** — model-ke step by step bhabte bola, final answer dewar age. Eta logic ar maths-er kaj-e khub bhalo. Kintu CoT-e kono external tool thake na, sudhu nijer bhetore reasoning.

**ReAct (Reasoning + Acting)** — CoT-er sathe action mishano. Model step by step bhabbe, majhe majhe tool use korbe, result dekhbe, abar bhabbe. Eta holo agent-er asol pattern:

- Thought: Paris-er weather kemon janate hobe.
- Action: Search weather in Paris
- Observation: 18°C, cloudy
- Thought: ebar answer dite pari.

ReAct vs CoT: dutoi step-by-step logic kore, kintu ReAct-e tool ache, CoT-e nei.

Aajkal onek model (jemon DeepSeek R1, OpenAI o1) answer dewar age bhabar jonno fine-tune kora — tai tader khetre alada kore Thought lekha optional hote pare, kintu loop-ta ekhono eki.

System prompt-e ei cycle-er niyom gulo bake kora thake: agent-er behaviour, tool-er list, ar Thought-Action-Observation format.

## 7. Actions — environment-er sathe kaj

Action holo agent-er environment-er sathe interact kora. Tool call korai sobcheye common action.

Action korte hole 4-ta step lage:
1. LLM janbe kon tool ache — system prompt-er description theke.
2. LLM structured format-e bolbe kon tool, ki argument.
3. Agent sei response parse kore tool call ber korbe.
4. Tool run hobe, result LLM-ke ferot jabe.

Jemon: Alfred-er weather janate hole, se weather API tool call korbe — ete se static knowledge-er baire giye real-time data pabe. Etai agent-ke chatbot theke alada kore.

## 8. Observe — feedback theke shekha

Observation holo agent-er action-er consequence dekha. Eta diye agent bojhe action-ta successful holo kina, ki data pelam, ar porer step-e ki bodlate hobe.

Observation-er kaj:
- Feedback collect kora — tool ki ferot dilo.
- Reflect kora — plan thik chilo kina.
- Adapt kora — dorkar hole notun plan banano.

Observation chara agent andher moto kaj korto — se jantei parto na tar action-er result ki holo.

## 9. smolagents diye first agent — Alfred

`smolagents` holo Hugging Face-er lightweight agent framework. Etar CodeAgent holo default agent type.

CodeAgent ki kore? LLM Python code likhe, ar agent sei code run kore action complete kore. Eta JSON tool call-er cheye bhalo, karon code-e ekbare onek step, loop, ar calculation kora jay. smolagents-er main abstraction holo `MultiStepAgent`, ar `CodeAgent` tar ekta special rokom.

Install:
```bash
pip install smolagents -U
```

Course-er Alfred example-e Alfred Wayne Manor-e ekta party plan korche:
- **Playlist**: `DuckDuckGoSearchTool` diye web search kore party music khoja.
- **Menu**: `@tool` decorator diye nijer `suggest_menu` tool banano — occasion hishebe casual / formal / superhero menu dey.
- **Time calculation**: party-er kaj gulo — drinks 30 min, decoration 60 min, menu 45 min, music 45 min — mot 180 min. Ekhon theke shuru korle kotokhon-e ready hobe, seta code diye hisheb kora.
- **Share**: `agent.push_to_hub('username/AlfredAgent')` diye agent-ke Hugging Face Hub-e share kora jay, ar `CodeAgent.from_hub(...)` diye abar load kora jay.

Amar banano example-e ei eki jinish ache, kintu key charao cholbe — file: `~/workspace/hf-agents-course/unit1-alfred/alfred.py`

### Amar Alfred example — ki kore

- 3-ta tool: `suggest_menu(occasion)`, `party_ready_time(minutes)`, `count_guests(guest_list)`
- Key chara local run: Think → Act → Observe step gulo print kore, asol tool call kore.
- `HF_TOKEN` thakle `--smolagents` flag-e asol smolagents `CodeAgent` + `InferenceClientModel` diye cholbe.
- Test: 5-ta test, shob pass.

Run koro:
```bash
cd ~/workspace/hf-agents-course/unit1-alfred
python3 -m venv .venv && .venv/bin/pip install -q smolagents pytest
.venv/bin/python alfred.py "Prepare a formal menu for the party. Tasks take 30 + 60 + 45 + 45 minutes."
.venv/bin/python -m pytest test_alfred.py -q
```

Example output: formal menu — 3-course dinner with wine and dessert; 180 min pore party ready.

## 10. Unit 1-er main takeaway — ek line-e

Agent = LLM (brain) + Tools (body) + Think → Act → Observe loop. LLM bhabbe, tool diye kaj korbe, result dekhe abar bhabbe — goal complete na howa porjonto.

## Practice questions — tumi nije try koro

1. Chatbot ar Agent-er moddhe asol parthokko ki? Ekta example diye bojhao.
2. Alfred-ke coffee banate hole Thought, Action, ar Observation — prottek-ta ki hobe, lekho.
3. LLM-ke keno agent-er brain bola hoy? LLM eka ki ki korte pare na?
4. System, user, ar assistant message-er kaj ki? Ekta chhoto conversation-er message list lekho.
5. Chat template keno dorkar? Dui-ta alada model-er jonno eki conversation-er prompt ki bhabe alada hote pare?
6. Tool-er description keno code-er cheyeo beshi important hote pare?
7. Read-only tool ar action tool-er moddhe parthokko ki? Prottek-tar 2-ta kore example dao.
8. CoT ar ReAct-er moddhe parthokko ki? Kon kaj-e konta bhalo?
9. Observation jodi error dey, agent-er ki kora uchit?
10. Alfred example-e `suggest_menu`-te notun ekta occasion "birthday" add koro — code bodle test koro.
11. Amar `alfred.py`-te ekta notun tool add koro — jemon `find_best_catering()` — jeta Gotham-er best catering service-er naam ferot dey.
12. Party-er task gulo bodle dao (drinks 20 min, decoration 90 min) — total time ar ready time ki hobe, `party_ready_time` diye ber koro.

---
Sources: Hugging Face Agents Course Unit 1 introduction page (porechi), ar Unit 1-er sub-topic page gulo (Messages and Special Tokens, Thought-Action-Observation cycle, Thoughts/ReAct, Code Agents) — search-indexed copy theke porechi, karon course site-ta oi somoy 429 rate limit dichhilo. Quiz-ta ekhane kora hoyni — seta tumi nije tomar account-e debe.

---

## Real smolagents run — 2026-12-12 (honest result)

The real smolagents run did **not** succeed. Two attempts, both failed:

**Attempt 1 — default model (`InferenceClientModel(token=HF_TOKEN)`, model Qwen/Qwen3-Next-80B-A3B-Thinking):**

```
smolagents.utils.AgentGenerationError: Error in generating model output:
Cannot select auto-router when using non-Hugging Face API key.
```

The stored token reaches the agent as a surrogate (`hsurr:...`), which
`huggingface_hub` does not recognise as a Hugging Face API key, so it refuses
to select the auto-router.

**Attempt 2 — same default model, explicit provider `hf-inference`:**

```
huggingface_hub.errors.HfHubHTTPError: 403 Forbidden: This authentication
method does not have sufficient permissions to call Inference Providers on
behalf of user Brucedeb88.
Cannot access content at: https://router.huggingface.co/hf-inference/models/Qwen/Qwen3-Next-80B-A3B-Thinking/v1/chat/completions.
```

The stored token `alfred-unit1` is fine-grained read-only (`repo.content.read`
only). It has no Inference Providers permission.

**Fix:** create a Hugging Face token with the "Make calls to Inference
Providers" permission and run with it as `HF_TOKEN`. The local no-key run and
all 5 tests pass (see README.md).
