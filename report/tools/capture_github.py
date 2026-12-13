"""Capture public GitHub pages of the repository used as evidence in the report."""
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
from playwright.sync_api import sync_playwright
OUT=str(ROOT/"screenshots/artifacts/github")
pages=[("01-repozitoriy","https://github.com/Akira-vs96/SaparTravel"),
       ("02-actions-zhumys-agyndary","https://github.com/Akira-vs96/SaparTravel/actions"),
       ("03-ci-workflow","https://github.com/Akira-vs96/SaparTravel/actions/workflows/ci.yml"),
       ("04-deploy-workflow","https://github.com/Akira-vs96/SaparTravel/actions/workflows/deploy-public.yml"),
       ("05-kommitter-tarihy","https://github.com/Akira-vs96/SaparTravel/commits/main"),
       ("06-kontributorlar","https://github.com/Akira-vs96/SaparTravel/graphs/contributors"),
       ("07-project-takta","https://github.com/users/Akira-vs96/projects/2"),
       ("08-issues","https://github.com/Akira-vs96/SaparTravel/issues?q=is%3Aissue"),
       ("09-pull-requests","https://github.com/Akira-vs96/SaparTravel/pulls?q=is%3Apr"),
       ("10-deployments","https://github.com/Akira-vs96/SaparTravel/deployments"),
       ("11-public-site-health","https://sapartravel.onrender.com/api/v1/health")]
with sync_playwright() as pw:
    b=pw.chromium.launch(); c=b.new_context(viewport={"width":1440,"height":900},locale="en-US")
    for n,u in pages:
        p=c.new_page()
        try:
            r=p.goto(u,wait_until="domcontentloaded",timeout=60000); p.wait_for_timeout(5000)
            p.screenshot(path=f"{OUT}/{n}.png"); print(n,r.status if r else None,p.url[:90])
        except Exception as e: print(n,"ERR",str(e)[:100])
        p.close()
    b.close()
