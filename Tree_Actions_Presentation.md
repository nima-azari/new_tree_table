---
marp: true
theme: default
paginate: true
size: 16:9
style: |
  section {
    font-size: 18px;
    padding: 40px;
  }
  h1 { font-size: 32px; color: #2563eb; margin-bottom: 16px; }
  h2 { font-size: 24px; color: #1e40af; margin-bottom: 12px; }
  h3 { font-size: 20px; margin-bottom: 8px; }
  table { font-size: 14px; width: 100%; }
  th { background: #f1f5f9; }
  code { font-size: 12px; }
  pre { font-size: 11px; padding: 12px; }
  .columns { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  .small { font-size: 14px; }
  .mermaid { text-align: center; }
---

# 🌳 Tree++ Actions Widget

**Direct Triplestore Integration** — No Rule Engine Required

| Feature | Description |
|---------|-------------|
| 🔗 **URI Generation** | Auto-generate resource URIs on creation |
| ➕ **CRUD Operations** | Create, Read, Update, Delete nodes |
| 📡 **Direct SPARQL** | Widget talks directly to triplestore |
| ✅ **Confirmation** | Dialogs for destructive actions |

> 📎 **Interactive Wireframe:** [Tree_Actions_Wireframe.html](Tree_Actions_Wireframe.html)

---

# Slide 1: UI Design

<div class="columns">
<div>

### Action Buttons (on hover)
| Button | Action |
|--------|--------|
| ✏️ | Edit properties |
| ➕ | Add child node |
| ↗️ | Move/reparent |
| 🗑️ | Delete (with confirm) |

### Context Menu (right-click)
- Add Child, Edit, Duplicate
- Move to..., Copy URI
- Delete

</div>
<div>

### Workflow
```
User Click → Generate URI → Modal → SPARQL → Refresh
```

### Modals
- **Add**: Label input + URI preview
- **Edit**: Property form
- **Delete**: Confirmation with child count

</div>
</div>

---

# Slide 2: Two Approaches

<div class="columns">
<div>

## Approach A: Generic SPARQL
*Full flexibility — write your own queries*

```json
{
  "type": "sparql-update",
  "query": "INSERT DATA { ... }",
  "graph": "{{ontologyGraph}}"
}
```

✅ Maximum flexibility
✅ Any operation possible
❌ Requires SPARQL knowledge
❌ More error-prone

</div>
<div>

## Approach B: Preset Functions
*Select from 5-6 predefined operations*

```json
{
  "type": "preset",
  "operation": "CREATE_NODE",
  "label": "{{inputValue}}"
}
```

✅ Easy to configure
✅ Validated inputs
❌ Limited to preset ops
❌ Less flexible

</div>
</div>

---

# Slide 2 (cont): Actions Comparison Table

| Action | Approach A (Generic) | Approach B (Preset) |
|--------|---------------------|---------------------|
| **Add Node** | `sparql-update` with INSERT query | `preset: CREATE_NODE` |
| **Delete Node** | `sparql-update` with DELETE query | `preset: DELETE_NODE` |
| **Edit Property** | `sparql-update` with DELETE/INSERT | `preset: MODIFY_PROPERTY` |
| **Move Node** | `sparql-update` to change parent | `preset: MOVE_NODE` |
| **Generate URI** | `generate-uri` action | Built into CREATE_NODE |
| **Custom Query** | ✅ Full SPARQL support | ❌ Not available |

**Recommendation:** Hybrid — Presets for common ops, Generic for advanced users

---

# Slide 3: JSON Schema

```mermaid
graph LR
    A[nodeActions] --> B[Array of Actions]
    B --> C{Action Type}
    C -->|publish| D[topic + value]
    C -->|generate-uri| E[pattern + outputVar]
    C -->|sparql-update| F[query + graph + params]
    C -->|preset| G[operation + parameters]
    G --> H[CREATE_NODE]
    G --> I[DELETE_NODE]
    G --> J[MODIFY_PROPERTY]
    G --> K[MOVE_NODE]
    G --> L[DUPLICATE_SUBTREE]
```

<div class="small">

| Property | Type | Description |
|----------|------|-------------|
| `icon` | string | Button icon (radix-* or fa-*) |
| `label` | string | Tooltip text |
| `hidden` | bool/string | Conditional visibility |
| `confirmation` | object | `{message, yesLabel, noLabel}` |
| `actions` | array | Sequential action list |

</div>

---

# Slide 3 (cont): JSON Example

<div class="columns">
<div>

### Approach A: Generic
```json
{
  "icon": "radix-file-plus",
  "label": "Add Child",
  "actions": [
    {
      "type": "generate-uri",
      "pattern": "{{baseUri}}/{{uuid}}",
      "outputVariable": "newUri"
    },
    {
      "type": "sparql-update",
      "graph": "{{graph}}",
      "query": "INSERT DATA { <{{newUri}}> a owl:Class ; rdfs:label '{{label}}' ; rdfs:subClassOf <{{uri}}> }"
    },
    {
      "type": "publish",
      "topic": "refresh",
      "value": "{{timestamp}}"
    }
  ]
}
```

</div>
<div>

### Approach B: Preset
```json
{
  "icon": "radix-file-plus",
  "label": "Add Child",
  "actions": [
    {
      "type": "preset",
      "operation": "CREATE_NODE",
      "parameters": {
        "parentUri": "{{uri}}",
        "label": "{{inputLabel}}",
        "classType": "owl:Class"
      }
    }
  ]
}
```

**Delete with Confirmation:**
```json
{
  "icon": "radix-trash",
  "confirmation": {
    "message": "Delete {{label}}?"
  },
  "actions": [
    { "type": "preset", "operation": "DELETE_NODE" }
  ]
}
```

</div>
</div>

---

# Slide 4: UI & Config Differences

<div class="columns">
<div>

### Approach A: Config UI
- SPARQL editor with syntax highlighting
- Parameter mapping interface
- Query validation
- "Advanced mode" toggle

### Config Complexity
```
High — User writes SPARQL
```

### Use Case
Power users, custom ontology operations

</div>
<div>

### Approach B: Config UI
- Dropdown: Select operation
- Form fields for parameters
- No SPARQL exposure
- Guided wizard

### Config Complexity
```
Low — Just fill in fields
```

### Use Case
Standard CRUD, non-technical users

</div>
</div>

---

# Summary

| Aspect | Approach A (Generic) | Approach B (Preset) |
|--------|---------------------|---------------------|
| **Flexibility** | 🟢 High | 🟡 Medium |
| **Ease of Use** | 🟡 Medium | 🟢 High |
| **Error Risk** | 🔴 Higher | 🟢 Lower |
| **Config Size** | Larger | Smaller |
| **SPARQL Required** | Yes | No |

### Available Presets (Approach B)
`CREATE_NODE` · `DELETE_NODE` · `MODIFY_PROPERTY` · `MOVE_NODE` · `DUPLICATE_SUBTREE` · `GENERATE_URI`

### URI Patterns
`{{baseUri}}/{{uuid}}` · `{{baseUri}}/{{type}}/{{sequence}}` · `{{baseUri}}/{{hash:label}}`

---

# Next Steps

1. ✅ Review & approve approach (A, B, or Hybrid)
2. 🎨 Finalize UI based on wireframe
3. 📐 Complete JSON schema specification
4. 🔧 Implementation sprint

**Files:**
- [Tree_Actions_Wireframe.html](Tree_Actions_Wireframe.html) — Interactive UI mockup
- [Tree_Actions_Presentation.md](Tree_Actions_Presentation.md) — This presentation

