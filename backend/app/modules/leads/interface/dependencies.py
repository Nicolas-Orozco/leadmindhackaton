from app.modules.leads.domain.use_cases.get_all_case import GetAllLeadsCase
from app.modules.leads.domain.use_cases.publish_case import PublishMetaLeadCase
from app.modules.leads.domain.use_cases.get_lead_by_id_case import GetLeadById
from app.modules.leads.domain.use_cases.change_status_flag import SetLeadBotStatus
from app.modules.leads.domain.lead_repo import MetaLeadRepository

from app.modules.leads.interface.repo import get_lead_repo

from fastapi import Depends

def get_all_leads_case(
    repo: MetaLeadRepository = Depends(get_lead_repo)
) -> GetAllLeadsCase:
    return GetAllLeadsCase(repo)

def get_publish_lead_case(
    repo: MetaLeadRepository = Depends(get_lead_repo)
) -> PublishMetaLeadCase:
    return PublishMetaLeadCase(repo)

def get_get_lead_by_id_case(
    repo: MetaLeadRepository = Depends(get_lead_repo)
) -> GetLeadById:
    return GetLeadById(repo)

def get_set_lead_bot_status_case(
    repo: MetaLeadRepository = Depends(get_lead_repo)
) -> SetLeadBotStatus:
    return SetLeadBotStatus(repo)