"""Flask API routes."""
from flask import Blueprint, request, redirect, url_for, abort, send_file, current_app, jsonify

from lib.chaos import (
    GeneratorSettings,
    normalize_settings,
    generate_page,
    worsen_settings,
    DEFAULT_SECTIONS,
)
from lib.store import put_generation


api_bp = Blueprint("api", __name__)


@api_bp.route("/generate", methods=["POST"])
def generate():
    """Create a new generation from form data."""
    # Parse form fields
    category = request.form.get('category', 'startup')
    layout_id = request.form.get('layout_id', 'classic-vertical')
    sections = request.form.getlist('sections')
    if not sections:
        sections = DEFAULT_SECTIONS

    color_scheme_id = request.form.get('color_scheme_id', 'geocities-lagoon')
    font_scheme_id = request.form.get('font_scheme_id', 'classic-disaster')
    chaos_level = int(request.form.get('chaos_level', 5))

    # Parse interruption checkboxes
    interruptions = {
        'ticker': 'ticker' in request.form,
        'cookie_banner': 'cookie_banner' in request.form,
        'exit_popup': 'exit_popup' in request.form,
        'newsletter_popup': 'newsletter_popup' in request.form,
        'floating_ad': 'floating_ad' in request.form,
        'purchase_toasts': 'purchase_toasts' in request.form,
        'urgency_bar': 'urgency_bar' in request.form,
    }

    seed = int(request.form.get('seed', 12345))

    # Create settings dict and normalize (apply defaults)
    settings_dict = {
        'category': category,
        'layout_id': layout_id,
        'sections': sections,
        'color_scheme_id': color_scheme_id,
        'font_scheme_id': font_scheme_id,
        'chaos_level': chaos_level,
        'interruptions': interruptions,
        'seed': seed,
    }
    settings = normalize_settings(settings_dict)

    gen = generate_page(seed, settings)
    put_generation(gen)

    return redirect(url_for('views.preview', gen_id=gen.id))


@api_bp.route("/sabotage", methods=["POST"])
def sabotage():
    """Worsen an existing generation, then redirect to generator with settings pre-filled."""
    import dataclasses as _dc, base64 as _b64, json as _json
    from lib.store import get_generation

    gen_id = request.form.get('id')
    if not gen_id:
        abort(400)

    gen = get_generation(gen_id)
    if gen is None:
        abort(404)

    worsened = worsen_settings(gen.settings)
    settings_dict = _dc.asdict(worsened)
    encoded = _b64.urlsafe_b64encode(_json.dumps(settings_dict).encode()).decode().rstrip('=')
    return redirect(url_for('views.generator', restore=encoded, step=5))


@api_bp.route("/download/<string:gen_id>")
def download(gen_id: str):
    """Download ZIP export of a generation."""
    # Import here to avoid circular imports
    from lib.store import get_generation

    gen = get_generation(gen_id)
    if gen is None:
        abort(404)

    # Import ZIP export function
    from lib.zip_export import build_zip

    zip_bytes = build_zip(gen)

    from io import BytesIO
    buf = BytesIO(zip_bytes)
    buf.seek(0)

    return send_file(
        buf,
        mimetype='application/zip',
        as_attachment=True,
        download_name=f'disaster-{gen.seed}.zip',
    )
