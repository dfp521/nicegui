from nicegui import Client, ui
from nicegui.testing import Screen


def test_client_delete_removes_from_instances(screen: Screen):
    @ui.page('/')
    def page():
        ui.label('Hello')

    screen.open('/')
    non_shared = [c for c in Client.instances.values() if not c.shared]
    assert len(non_shared) == 1

    client = non_shared[0]
    client_id = client.id
    assert client_id in Client.instances

    client.delete()
    assert client_id not in Client.instances
    assert client._deleted  # pylint: disable=protected-access


def test_client_delete_is_idempotent(screen: Screen):
    @ui.page('/')
    def page():
        ui.label('Hello')

    screen.open('/')
    non_shared = [c for c in Client.instances.values() if not c.shared]
    client = non_shared[0]
    client_id = client.id

    client.delete()
    assert client_id not in Client.instances

    # calling delete again must not raise
    client.delete()
    assert client_id not in Client.instances
    assert client._deleted  # pylint: disable=protected-access
