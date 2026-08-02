from django.shortcuts import render, Http404

CAREER_OPENINGS = {
    "senior-django-engineer": {
        "title": "Senior Django Backend Engineer",
        "slug": "senior-django-engineer",
        "location": "Remote (Global)",
        "type": "Full-Time",
        "experience": "5+ Years",
        "department": "Engineering",
        "tagline": "Lead backend architecture, optimize database queries, and shape clean APIs.",
        "description": "We are seeking a senior backend specialist to drive core software development, refine server execution logic, and maintain high test coverage across our custom client builds.",
        "duties": [
            "Architect and construct fast RESTful APIs utilizing Django REST Framework.",
            "Analyze and optimize slow database queries and design efficient database indices.",
            "Configure Docker containers and construct automatic GitHub Actions CI/CD pipelines.",
            "Write comprehensive, clean unit tests for active views and models."
        ],
        "requirements": [
            "Advanced experience with Python and Django framework components.",
            "Proficient in PostgreSQL database optimization and caching with Redis.",
            "Deep understanding of software architecture patterns, migrations, and settings.",
            "Strong communication skills and comfortable working in remote environments."
        ]
    },
    "senior-ui-ux-engineer": {
        "title": "Senior UI/UX & Frontend Engineer",
        "slug": "senior-ui-ux-engineer",
        "location": "Remote (Global)",
        "type": "Full-Time",
        "experience": "4+ Years",
        "department": "Product Design",
        "tagline": "Craft beautiful responsive layouts, custom CSS tokens, and fluid interactions.",
        "description": "We are looking for a visual and technical designer to bridge the gap between static wireframes and responsive web code. You will build glassmorphic UI systems and maintain layout consistency.",
        "duties": [
            "Prototype custom interfaces and animations in Figma.",
            "Convert design mocks into highly optimized CSS templates using Bootstrap 5.",
            "Ensure that interactive modules comply with WCAG accessibility principles.",
            "Optimize frontend loading times and render performance."
        ],
        "requirements": [
            "Strong portfolio demonstrating layout design, custom typography, and CSS micro-interactions.",
            "Proficient with JavaScript and utility CSS frameworks.",
            "Experience structuring CSS design tokens (spacing, color palettes, fonts).",
            "Attention to visual detail, alignment grids, and spacing margins."
        ]
    }
}

def career_list(request):
    return render(request, 'careers/list.html', {'jobs': CAREER_OPENINGS.values()})

def career_detail(request, slug):
    job = CAREER_OPENINGS.get(slug)
    if not job:
        raise Http404("Job opening not found")
    return render(request, 'careers/detail.html', {'job': job})
