from pytest_mock import MockerFixture

def get_mock_lead_repo(mocker: MockerFixture):
    repo_mock = mocker.AsyncMock()
    repo_mock.save.return_value = None 
    return repo_mock