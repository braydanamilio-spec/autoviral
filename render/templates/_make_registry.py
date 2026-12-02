# NOTE: registry.json was hand-edited after generation (case/needs fields). Do not regenerate without re-applying them.
import json, os, re
T=os.environ["TMPDIR"]
sl=lambda x: x.get("slug") or re.sub(r"[^a-z0-9]","",x["title"].lower())
d16={sl(x):x for x in json.load(open(T+"/si.json"))}; d15={sl(x):x for x in json.load(open(T+"/si15.json"))}
B={
 "claude":("Claude",["claude","claude.ai"],"claude","16.30.0",False),
 "claude-code":("Claude Code",["claude code","claude-code"],"claude","16.30.0",False),
 "anthropic":("Anthropic",["anthropic"],"anthropic","16.30.0",False),
 "chatgpt":("ChatGPT",["chatgpt","chat gpt","gpt-4","gpt-5","gpt4","gpt5"],"openai","15.0.0",False),
 "openai":("OpenAI",["openai"],"openai","15.0.0",False),
 "gemini":("Gemini",["gemini","google gemini"],"googlegemini","16.30.0",False),
 "google":("Google",["google"],"google","16.30.0",False),
 "cursor":("Cursor",["Cursor"],"cursor","16.30.0",True),
 "github":("GitHub",["github"],"github","16.30.0",False),
 "copilot":("GitHub Copilot",["github copilot","copilot"],"githubcopilot","16.30.0",False),
 "vscode":("VS Code",["vs code","vscode","visual studio code"],None,None,False),
 "huggingface":("Hugging Face",["hugging face","huggingface"],"huggingface","16.30.0",False),
 "python":("Python",["python"],"python","16.30.0",False),
 "docker":("Docker",["docker"],"docker","16.30.0",False),
 "notion":("Notion",["notion"],"notion","16.30.0",False),
 "perplexity":("Perplexity",["perplexity"],"perplexity","16.30.0",False),
 "ollama":("Ollama",["ollama"],"ollama","16.30.0",False),
 "llama":("LLaMA",["llama","llama 3"],"meta","16.30.0",False),
 "meta":("Meta",["Meta"],"meta","16.30.0",True),
 "mistral":("Mistral",["mistral"],"mistralai","16.30.0",False),
 "deepseek":("DeepSeek",["deepseek"],"deepseek","16.30.0",False),
 "langchain":("LangChain",["langchain"],"langchain","16.30.0",False),
 "pytorch":("PyTorch",["pytorch"],"pytorch","16.30.0",False),
 "tensorflow":("TensorFlow",["tensorflow"],"tensorflow","16.30.0",False),
 "nvidia":("NVIDIA",["nvidia","cuda"],"nvidia","16.30.0",False),
 "nodejs":("Node.js",["node.js","nodejs"],"nodedotjs","16.30.0",False),
 "typescript":("TypeScript",["typescript"],"typescript","16.30.0",False),
 "javascript":("JavaScript",["javascript"],"javascript","16.30.0",False),
 "react":("React",["React"],"react","16.30.0",True),
 "linux":("Linux",["linux"],"linux","16.30.0",False),
 "vercel":("Vercel",["vercel"],"vercel","16.30.0",False),
 "supabase":("Supabase",["supabase"],"supabase","16.30.0",False),
 "postgres":("PostgreSQL",["postgresql","postgres"],"postgresql","16.30.0",False),
 "zapier":("Zapier",["zapier"],"zapier","16.30.0",False),
 "n8n":("n8n",["n8n"],"n8n","16.30.0",False),
 "windsurf":("Windsurf",["windsurf"],"windsurf","16.30.0",False),
 "openrouter":("OpenRouter",["openrouter"],"openrouter","16.30.0",False),
 "lmstudio":("LM Studio",["lm studio","lmstudio"],"lmstudio","16.30.0",False),
 "cloudflare":("Cloudflare",["cloudflare"],"cloudflare","16.30.0",False),
 "groq":("Groq",["groq"],None,None,False),
 "xai":("xAI Grok",["grok","xai"],None,None,False),
}
out={}
for k,(name,al,slug,ver,case) in B.items():
    e=dict(name=name,aliases=al,case=case,kind="logo" if slug else "badge")
    if slug:
        src=(d15 if ver=="15.0.0" else d16)[slug]
        assert os.path.exists(f"{slug}.svg"),slug
        e.update(file=f"{slug}.svg",hex=src["hex"],source=f"Simple Icons v{ver} (icons CC0-1.0); logo is a trademark of its owner",version=ver)
    else: e.update(file=None,hex=None,source="no icon available: neutral text badge (exact product name), no logo drawn")
    out[k]=e
meta=dict(_note="Logos identify the products discussed; they imply no endorsement/partnership. Trademarks belong to their owners. Add products here (aliases per language) and drop the SVG next to this file.",
          simple_icons_versions=["16.30.0","15.0.0 (openai only: removed from later releases)"])
json.dump(dict(meta=meta,brands=out),open("registry.json","w"),ensure_ascii=False,indent=1)
print(len(out),sum(1 for v in out.values() if v['kind']=='badge'),"badges")
