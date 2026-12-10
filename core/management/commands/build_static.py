"""
Bake the Django brochure site into static HTML for GitHub Pages.
"""

from pathlib import Path
import shutil

from django.conf import settings
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.test import Client


# Paths that have templates and should be published.
PAGES = [
    ("/", "index.html"),
    ("/about/", "about/index.html"),
    ("/services/", "services/index.html"),
    ("/projects/", "projects/index.html"),
    ("/contact/", "contact/index.html"),
    (
        "/projects/luxury-service-apartment/",
        "projects/luxury-service-apartment/index.html",
    ),
    ("/projects/wuse-housing-scheme/", "projects/wuse-housing-scheme/index.html"),
    (
        "/projects/maitama-luxury-estate/",
        "projects/maitama-luxury-estate/index.html",
    ),
]


class Command(BaseCommand):
    help = "Build a static site into ./public for GitHub Pages"

    def handle(self, *args, **options):
        output_dir = Path(settings.BASE_DIR) / "public"
        if output_dir.exists():
            shutil.rmtree(output_dir)
        output_dir.mkdir(parents=True)

        # Collect static assets into public/static (skip Django admin assets)
        call_command(
            "collectstatic",
            interactive=False,
            verbosity=1,
            clear=True,
            ignore_patterns=["admin"],
        )

        client = Client()
        for url, relative_path in PAGES:
            response = client.get(url)
            if response.status_code != 200:
                raise SystemExit(
                    f"Failed to render {url}: HTTP {response.status_code}"
                )
            target = output_dir / relative_path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(response.content)
            self.stdout.write(self.style.SUCCESS(f"Wrote {relative_path}"))

        # GitHub Pages helpers
        (output_dir / ".nojekyll").write_text("")
        cname_src = Path(settings.BASE_DIR) / "CNAME"
        if cname_src.exists():
            shutil.copy(cname_src, output_dir / "CNAME")

        # Simple 404 that sends visitors home
        (output_dir / "404.html").write_text(
            "<!DOCTYPE html><html><head>"
            '<meta http-equiv="refresh" content="0; url=/" />'
            "<title>Not Found</title></head>"
            "<body><p>Page not found. <a href='/'>Go home</a>.</p></body></html>\n"
        )

        self.stdout.write(self.style.SUCCESS(f"Static site ready at {output_dir}"))
