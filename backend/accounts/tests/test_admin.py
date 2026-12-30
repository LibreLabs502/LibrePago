import pytest
from django.contrib import admin
from django.test import RequestFactory
from django.urls import reverse

from accounts.admin import UserAdmin, UserCreationForm
from accounts.models import User


@pytest.fixture
def model_admin():
    return UserAdmin(User, admin.site)


def make_request(user):
    request = RequestFactory().get("/admin/")
    request.user = user
    return request


def test_superuser_has_all_user_admin_permissions(model_admin):
    request = make_request(User(username="root", is_superuser=True))

    assert model_admin.has_add_permission(request) is True
    assert model_admin.has_change_permission(request) is True
    assert model_admin.has_delete_permission(request) is True
    assert model_admin.has_view_permission(request) is True


def test_staff_has_no_user_admin_permissions(model_admin):
    staff = User(username="staff", is_staff=True)
    request = make_request(staff)

    assert model_admin.has_add_permission(request) is False
    assert model_admin.has_change_permission(request, staff) is False
    assert model_admin.has_delete_permission(request, staff) is False
    assert model_admin.has_view_permission(request, staff) is False


def test_admin_add_form_includes_custom_fields():
    form = UserCreationForm()

    assert "full_name" in form.fields
    assert "email" in form.fields
    assert "is_staff" in form.fields
    assert "is_superuser" in form.fields


@pytest.mark.django_db
def test_staff_cannot_access_user_admin_views(client):
    staff = User.objects.create_user(
        username="staff",
        full_name="Staff",
        email="staff@example.com",
        password="ClaveSegura123!",
        is_staff=True,
    )
    client.force_login(staff)

    assert client.get(reverse("admin:accounts_user_changelist")).status_code == 403
    assert client.get(reverse("admin:accounts_user_add")).status_code == 403
    assert (
        client.get(
            reverse("admin:accounts_user_change", args=[staff.pk])
        ).status_code
        == 403
    )
    assert (
        client.get(
            reverse("admin:accounts_user_delete", args=[staff.pk])
        ).status_code
        == 403
    )


@pytest.mark.django_db
def test_superuser_can_create_staff_user_from_admin(client):
    superuser = User.objects.create_superuser(
        username="root",
        full_name="Root",
        email="root@example.com",
        password="ClaveSegura123!",
    )
    client.force_login(superuser)

    response = client.post(
        reverse("admin:accounts_user_add"),
        {
            "username": "creado_admin",
            "full_name": "Creado Admin",
            "email": "creado@example.com",
            "is_staff": "on",
            "usable_password": "true",
            "password1": "ClaveSegura123!",
            "password2": "ClaveSegura123!",
        },
    )

    assert response.status_code == 302
    user = User.objects.get(username="creado_admin")
    assert user.full_name == "Creado Admin"
    assert user.email == "creado@example.com"
    assert user.is_staff is True
    assert user.is_superuser is False


@pytest.mark.django_db
def test_superuser_can_access_user_admin_views(client):
    superuser = User.objects.create_superuser(
        username="root",
        full_name="Root",
        email="root@example.com",
        password="ClaveSegura123!",
    )
    client.force_login(superuser)

    assert client.get(reverse("admin:accounts_user_changelist")).status_code == 200
    assert client.get(reverse("admin:accounts_user_add")).status_code == 200
    assert (
        client.get(
            reverse("admin:accounts_user_change", args=[superuser.pk])
        ).status_code
        == 200
    )
