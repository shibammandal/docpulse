from fastapi import APIRouter, Request, Header, HTTPException
import hmac
import hashlib
import os

router = APIRouter(tags=["webhooks"])

# GITHUB_WEBHOOK_SECRET should be set in environment variables
WEBHOOK_SECRET = os.getenv("GITHUB_WEBHOOK_SECRET", "dev_secret")

def verify_signature(payload: bytes, signature: str) -> bool:
    """Verify GitHub webhook signature."""
    if not signature:
        return False
    mac = hmac.new(WEBHOOK_SECRET.encode(), msg=payload, digestmod=hashlib.sha256)
    expected_mac = "sha256=" + mac.hexdigest()
    return hmac.compare_digest(expected_mac, signature)

@router.post("/github")
async def github_webhook(
    request: Request,
    x_github_event: str = Header(None),
    x_hub_signature_256: str = Header(None)
):
    """Receive webhooks from DocPulse GitHub App."""
    payload = await request.body()
    
    if not verify_signature(payload, x_hub_signature_256):
        raise HTTPException(status_code=400, detail="Invalid signature")

    data = await request.json()
    
    # Handle different GitHub events
    if x_github_event == "installation":
        action = data.get("action")
        install_id = data.get("installation", {}).get("id")
        return {"msg": f"Installation {action}", "id": install_id}
        
    elif x_github_event == "push":
        repo_name = data.get("repository", {}).get("full_name")
        commits = data.get("commits", [])
        return {"msg": "Push received", "repo": repo_name, "commits_count": len(commits)}

    return {"msg": f"Received event: {x_github_event}"}
