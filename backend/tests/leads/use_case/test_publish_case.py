from app.modules.leads.domain.use_cases.publish_case import PublishMetaLeadCase

from app.shared.dto.meta_lead_dto import MetaLeadDTO

class TestPublishLeadCase:
    async def test_register_success(self, mock_lead_repo):
        use_case = PublishMetaLeadCase(mock_lead_repo)
        dto = MetaLeadDTO(
            email="abelchocca@gmail.com", 
            phone_number="933130343",
            message="Me interesa este producto."
            )
        
        lead = await use_case.exec(dto)
        
        mock_lead_repo.save.assert_awaited_once()
        assert lead.email == "abelchocca@gmail.com"

    