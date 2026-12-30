from types import SimpleNamespace

from django.contrib.auth.models import AnonymousUser

from accounts.models import User
from accounts.permissions import IsStaff, IsSuperUser


def make_request(user):
    return SimpleNamespace(user=user)


def test_is_staff_allows_staff_user():
    request = make_request(User(username="staff", is_staff=True))

    assert IsStaff().has_permission(request, None) is True


def test_is_staff_denies_regular_user():
    request = make_request(User(username="normal"))

    assert IsStaff().has_permission(request, None) is False


def test_is_staff_denies_anonymous_user():
    request = make_request(AnonymousUser())

    assert IsStaff().has_permission(request, None) is False


def test_is_superuser_allows_superuser():
    request = make_request(User(username="root", is_staff=True, is_superuser=True))

    assert IsSuperUser().has_permission(request, None) is True


def test_is_superuser_denies_staff_user():
    request = make_request(User(username="staff", is_staff=True))

    assert IsSuperUser().has_permission(request, None) is False


def test_is_superuser_denies_anonymous_user():
    request = make_request(AnonymousUser())

    assert IsSuperUser().has_permission(request, None) is False
