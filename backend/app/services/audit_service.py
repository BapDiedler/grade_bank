from app.models.audit import AuditLog

def log_action(db, dossier_id, user_id, action, old=None, new=None):
    log = AuditLog(
        dossier_id=dossier_id,
        user_id=user_id,
        action=action,
        old_value=str(old),
        new_value=str(new)
    )
    db.add(log)
    db.commit()
