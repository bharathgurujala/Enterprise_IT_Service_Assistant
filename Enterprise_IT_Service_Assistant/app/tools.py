from datetime import datetime

ASSETS = {
    "AST-1001": {
        "device": "Dell Latitude 5440",
        "employee": "Nisha Rao",
        "department": "Finance",
        "status": "In service"
    },
    "AST-1002": {
        "device": "HP EliteBook 840",
        "employee": "Arjun Mehta",
        "department": "Engineering",
        "status": "In service"
    },
    "AST-1003": {
        "device": "Lenovo ThinkPad T14",
        "employee": "Maya Sen",
        "department": "Operations",
        "status": "Under repair"
    },
    "AST-1004": {
        "device": "Dell Precision 3581",
        "employee": "Kabir Das",
        "department": "Engineering",
        "status": "In service"
    }
}

TICKETS = {
    "INC-2041": {
        "category": "Laptop display",
        "priority": "High",
        "status": "In progress",
        "assigned_team": "Endpoint Support"
    },
    "INC-2042": {
        "category": "VPN access",
        "priority": "Medium",
        "status": "Waiting for user",
        "assigned_team": "Network Support"
    },
    "INC-2043": {
        "category": "Printer issue",
        "priority": "Low",
        "status": "Resolved",
        "assigned_team": "Workplace Technology"
    },
    "INC-2044": {
        "category": "Email access",
        "priority": "High",
        "status": "Open",
        "assigned_team": "Identity Support"
    }
}

SUPPORT_TEAMS = {
    "Endpoint Support":
        "Laptops, desktops, monitors and peripherals",

    "Network Support":
        "VPN, Wi-Fi and network access",

    "Identity Support":
        "Password and authentication issues",

    "Workplace Technology":
        "Printers, meeting rooms and collaboration devices"
}

INCIDENT_DRAFTS = []


def get_asset(asset_tag):
    asset_tag = asset_tag.upper().strip()

    asset = ASSETS.get(asset_tag)

    if not asset:
        return {
            "ok": False,
            "error": "Asset not found"
        }

    return {
        "ok": True,
        "asset_tag": asset_tag,
        **asset
    }


def get_ticket(ticket_id):
    ticket_id = ticket_id.upper().strip()

    ticket = TICKETS.get(ticket_id)

    if not ticket:
        return {
            "ok": False,
            "error": "Ticket not found"
        }

    return {
        "ok": True,
        "ticket_id": ticket_id,
        **ticket
    }


def list_support_teams():
    return {
        "ok": True,
        "teams": SUPPORT_TEAMS
    }


def prepare_incident_draft(
    asset_tag,
    issue_description,
    priority
):
    asset = get_asset(asset_tag)

    if not asset["ok"]:
        return asset

    if not issue_description.strip():
        return {
            "ok": False,
            "error": "Issue description required"
        }

    draft = {
        "draft_id":
        f"DR-{len(INCIDENT_DRAFTS)+1:03d}",

        "asset_tag": asset_tag,

        "priority": priority,

        "issue_description":
        issue_description,

        "status":
        "Awaiting Human Review",

        "created_at":
        datetime.now().isoformat()
    }

    INCIDENT_DRAFTS.append(draft)

    return {
        "ok": True,
        **draft
    }