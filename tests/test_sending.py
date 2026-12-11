from __future__ import annotations

import json

from pytest_httpx import HTTPXMock

import sdk_helo_email as helo


def test_send_transactional(
    client: helo.Helo, httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(
        method="POST",
        json={},
    )

    client.sending.send_transactional(
        from_={"email": "from@yourdomain.com", "name": "From name"},
        to=[{"email": "to@example.com", "name": "To name"}],
        cc=[{"email": "cc@example.com", "name": "Cc name"}],
        bcc=[{"email": "bcc@example.com", "name": "Bcc name"}],
        reply_to=[{"email": "reply-to@example.com", "name": "Reply-To name"}],
        subject="Hello from Helo",
        html="<html><body><h1>Hi there, new friend.</h1><p>This is a test message, delivered with <3 by Helo. </p></body></html>",
        text="This is a test message, delivered with <3 by Helo.",
        tracking={"opens": True, "links": True},
        attachments=[
            {
                "content": "SGVsbG8gd29ybGQ=",
                "contentId": "test-contentId",
                "contentType": "test-contentType",
                "fileName": "test-fileName",
                "disposition": helo.AttachmentDisposition.ATTACHMENT,
            },
        ],
        tags=["welcome", "onboarding"],
        channel_id="550e8400-e29b-41d4-a716-446655440000",
        idempotency_key="test-idempotency_key",
    )

    request = httpx_mock.get_request()
    assert request is not None
    assert request.method == "POST"
    assert request.url.path == "/send/transactional"
    assert json.loads(request.content) == {
        "from": {"email": "from@yourdomain.com", "name": "From name"},
        "to": [{"email": "to@example.com", "name": "To name"}],
        "cc": [{"email": "cc@example.com", "name": "Cc name"}],
        "bcc": [{"email": "bcc@example.com", "name": "Bcc name"}],
        "replyTo": [{"email": "reply-to@example.com", "name": "Reply-To name"}],
        "subject": "Hello from Helo",
        "html": "<html><body><h1>Hi there, new friend.</h1><p>This is a test message, delivered with <3 by Helo. </p></body></html>",
        "text": "This is a test message, delivered with <3 by Helo.",
        "tracking": {"opens": True, "links": True},
        "attachments": [
            {
                "content": "SGVsbG8gd29ybGQ=",
                "contentId": "test-contentId",
                "contentType": "test-contentType",
                "fileName": "test-fileName",
                "disposition": helo.AttachmentDisposition.ATTACHMENT,
            },
        ],
        "tags": ["welcome", "onboarding"],
    }
    assert "X-Helo-Channel-Id" in request.headers
    assert "X-Helo-Idempotency-Key" in request.headers


def test_send_transactional_batch(
    client: helo.Helo, httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(
        method="POST",
        json={"responses": [{"status": "example"}]},
    )

    client.sending.send_transactional_batch(
        requests=[
            {
                "from": {"email": "from@yourdomain.com", "name": "From name"},
                "to": [{"email": "to@example.com", "name": "To name"}],
                "subject": "Hello from Helo",
                "html": "<html><body><h1>Hi there, new friend.</h1><p>This is a test message, delivered with <3 by Helo. </p></body></html>",
                "text": "This is a test message, delivered with <3 by Helo.",
                "tags": ["welcome", "onboarding"],
            },
        ],
        validation=helo.BatchValidationMode.STRICT,
        channel_id="550e8400-e29b-41d4-a716-446655440000",
        idempotency_key="test-idempotency_key",
    )

    request = httpx_mock.get_request()
    assert request is not None
    assert request.method == "POST"
    assert request.url.path == "/send/transactional/batch"
    assert json.loads(request.content) == {
        "requests": [
            {
                "from": {"email": "from@yourdomain.com", "name": "From name"},
                "to": [{"email": "to@example.com", "name": "To name"}],
                "subject": "Hello from Helo",
                "html": "<html><body><h1>Hi there, new friend.</h1><p>This is a test message, delivered with <3 by Helo. </p></body></html>",
                "text": "This is a test message, delivered with <3 by Helo.",
                "tags": ["welcome", "onboarding"],
            },
        ],
        "validation": helo.BatchValidationMode.STRICT,
    }
    assert "X-Helo-Channel-Id" in request.headers
    assert "X-Helo-Idempotency-Key" in request.headers


def test_send_broadcast(
    client: helo.Helo, httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(
        method="POST",
        json={},
    )

    client.sending.send_broadcast(
        from_={"email": "test@example.com", "name": "test-name"},
        template={
            "subject": "Hello, {{name}}",
            "html": "<html><body><h1>Hi {{name}}.</h1><p>This is a broadcast, delivered with <3 by Helo.</p></body></html>",
            "text": "Hi {{name}}. This is a broadcast, delivered with <3 by Helo.",
            "inlineStyles": True,
            "mode": helo.TemplateMode.LIQUID,
        },
        messages=[
            {
                "to": [{"email": "test@example.com", "name": "test-name"}],
                "tags": ["test-tag"],
            },
        ],
        reply_to=[{"email": "test@example.com", "name": "test-name"}],
        tracking={"opens": True, "links": True},
        attachments=[
            {
                "content": "SGVsbG8gd29ybGQ=",
                "contentId": "test-contentId",
                "contentType": "test-contentType",
                "fileName": "test-fileName",
                "disposition": helo.AttachmentDisposition.ATTACHMENT,
            },
        ],
        tags=["test-tag"],
        channel_id="550e8400-e29b-41d4-a716-446655440000",
        idempotency_key="test-idempotency_key",
    )

    request = httpx_mock.get_request()
    assert request is not None
    assert request.method == "POST"
    assert request.url.path == "/send/broadcast"
    assert json.loads(request.content) == {
        "from": {"email": "test@example.com", "name": "test-name"},
        "template": {
            "subject": "Hello, {{name}}",
            "html": "<html><body><h1>Hi {{name}}.</h1><p>This is a broadcast, delivered with <3 by Helo.</p></body></html>",
            "text": "Hi {{name}}. This is a broadcast, delivered with <3 by Helo.",
            "inlineStyles": True,
            "mode": helo.TemplateMode.LIQUID,
        },
        "messages": [
            {
                "to": [{"email": "test@example.com", "name": "test-name"}],
                "tags": ["test-tag"],
            },
        ],
        "replyTo": [{"email": "test@example.com", "name": "test-name"}],
        "tracking": {"opens": True, "links": True},
        "attachments": [
            {
                "content": "SGVsbG8gd29ybGQ=",
                "contentId": "test-contentId",
                "contentType": "test-contentType",
                "fileName": "test-fileName",
                "disposition": helo.AttachmentDisposition.ATTACHMENT,
            },
        ],
        "tags": ["test-tag"],
    }
    assert "X-Helo-Channel-Id" in request.headers
    assert "X-Helo-Idempotency-Key" in request.headers


def test_send_broadcast_message(
    client: helo.Helo, httpx_mock: HTTPXMock
) -> None:
    httpx_mock.add_response(
        method="POST",
        json={},
    )

    client.sending.send_broadcast_message(
        from_={"email": "from@yourdomain.com", "name": "From name"},
        to=[{"email": "to@example.com", "name": "To name"}],
        cc=[{"email": "cc@example.com", "name": "Cc name"}],
        bcc=[{"email": "bcc@example.com", "name": "Bcc name"}],
        reply_to=[{"email": "reply-to@example.com", "name": "Reply-To name"}],
        subject="Hello from Helo",
        html="<html><body><h1>Hi there, new friend.</h1><p>This is a test message, delivered with <3 by Helo. </p></body></html>",
        text="This is a test message, delivered with <3 by Helo.",
        tracking={"opens": True, "links": True},
        attachments=[
            {
                "content": "SGVsbG8gd29ybGQ=",
                "contentId": "test-contentId",
                "contentType": "test-contentType",
                "fileName": "test-fileName",
                "disposition": helo.AttachmentDisposition.ATTACHMENT,
            },
        ],
        tags=["welcome", "onboarding"],
        channel_id="550e8400-e29b-41d4-a716-446655440000",
        idempotency_key="test-idempotency_key",
    )

    request = httpx_mock.get_request()
    assert request is not None
    assert request.method == "POST"
    assert request.url.path == "/send/broadcast/message"
    assert json.loads(request.content) == {
        "from": {"email": "from@yourdomain.com", "name": "From name"},
        "to": [{"email": "to@example.com", "name": "To name"}],
        "cc": [{"email": "cc@example.com", "name": "Cc name"}],
        "bcc": [{"email": "bcc@example.com", "name": "Bcc name"}],
        "replyTo": [{"email": "reply-to@example.com", "name": "Reply-To name"}],
        "subject": "Hello from Helo",
        "html": "<html><body><h1>Hi there, new friend.</h1><p>This is a test message, delivered with <3 by Helo. </p></body></html>",
        "text": "This is a test message, delivered with <3 by Helo.",
        "tracking": {"opens": True, "links": True},
        "attachments": [
            {
                "content": "SGVsbG8gd29ybGQ=",
                "contentId": "test-contentId",
                "contentType": "test-contentType",
                "fileName": "test-fileName",
                "disposition": helo.AttachmentDisposition.ATTACHMENT,
            },
        ],
        "tags": ["welcome", "onboarding"],
    }
    assert "X-Helo-Channel-Id" in request.headers
    assert "X-Helo-Idempotency-Key" in request.headers


async def test_send_transactional_async(
    async_client: helo.AsyncHelo, httpx_mock: HTTPXMock
) -> None:
    """The async resource is generated from the same operation, so one call proves the pair."""
    httpx_mock.add_response(
        method="POST",
        json={},
    )

    await async_client.sending.send_transactional(
        from_={"email": "from@yourdomain.com", "name": "From name"},
        to=[{"email": "to@example.com", "name": "To name"}],
        cc=[{"email": "cc@example.com", "name": "Cc name"}],
        bcc=[{"email": "bcc@example.com", "name": "Bcc name"}],
        reply_to=[{"email": "reply-to@example.com", "name": "Reply-To name"}],
        subject="Hello from Helo",
        html="<html><body><h1>Hi there, new friend.</h1><p>This is a test message, delivered with <3 by Helo. </p></body></html>",
        text="This is a test message, delivered with <3 by Helo.",
        tracking={"opens": True, "links": True},
        attachments=[
            {
                "content": "SGVsbG8gd29ybGQ=",
                "contentId": "test-contentId",
                "contentType": "test-contentType",
                "fileName": "test-fileName",
                "disposition": helo.AttachmentDisposition.ATTACHMENT,
            },
        ],
        tags=["welcome", "onboarding"],
        channel_id="550e8400-e29b-41d4-a716-446655440000",
        idempotency_key="test-idempotency_key",
    )

    request = httpx_mock.get_request()
    assert request is not None
    assert request.url.path == "/send/transactional"
