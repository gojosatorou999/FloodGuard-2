import re

with open('templates/old_index.html', 'r', encoding='utf-8') as f:
    old_content = f.read()

with open('templates/index.html', 'r', encoding='utf-8') as f:
    new_content = f.read()

# Extract old styles
old_style_match = re.search(r'<style>(.*?)</style>', old_content, re.DOTALL)
old_style = old_style_match.group(1) if old_style_match else ""

# Extract old scripts
old_script_match = re.search(r'{% block scripts %}(.*?){% endblock %}', old_content, re.DOTALL)
old_scripts = old_script_match.group(1) if old_script_match else ""

# Extract old dashboard HTML
# The dashboard starts at <div class="row mt-4"> and ends before </div>\n</div>\n{% endblock %}
dashboard_match = re.search(r'(<div class="row mt-4">.*?)(?=</div>\n</div>\n{% endblock %})', old_content, re.DOTALL)
dashboard_html = dashboard_match.group(1) if dashboard_match else ""

# In the new content, inject styles
new_content = new_content.replace('</style>', old_style + '\n</style>')

# Inject dashboard HTML right after the Incubation Section
incubation_end = '</div>\n    </div>'
dashboard_injected = False
if incubation_end in new_content:
    new_content = new_content.replace(incubation_end, incubation_end + '\n\n    <!-- Dashboard Section -->\n    <div class="mt-5">\n' + dashboard_html + '\n    </div>\n', 1)
    dashboard_injected = True

# Inject scripts at the end
new_content = new_content + '\n{% block scripts %}' + old_scripts + '{% endblock %}\n'

with open('templates/index.html', 'w', encoding='utf-8') as f:
    f.write(new_content)
    
print("Merge successful, dashboard injected:", dashboard_injected)
