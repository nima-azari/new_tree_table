import streamlit as st

st.set_page_config(
    page_title="Tree++ Actions Widget",
    page_icon="🌳",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main { padding: 1rem 2rem; }
    .tree-container {
        background: white;
        border-radius: 12px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        padding: 0;
        overflow: hidden;
    }
    .tree-header {
        background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%);
        color: white;
        padding: 16px 20px;
        font-weight: 600;
    }
    .node-row {
        display: flex;
        align-items: center;
        padding: 12px 16px;
        border-bottom: 1px solid #f1f5f9;
        cursor: pointer;
        transition: background 0.15s;
    }
    .node-row:hover { background: #f8fafc; }
    .node-row.selected { background: #dbeafe; border-left: 3px solid #2563eb; }
    .node-icon { margin-right: 12px; font-size: 18px; }
    .node-label { flex: 1; font-size: 14px; color: #334155; }
    .node-badge {
        background: #e2e8f0;
        color: #64748b;
        font-size: 11px;
        padding: 2px 8px;
        border-radius: 10px;
        margin-right: 12px;
    }
    .action-btn {
        width: 28px;
        height: 28px;
        border: none;
        border-radius: 6px;
        margin-left: 4px;
        cursor: pointer;
        display: inline-flex;
        align-items: center;
        justify-content: center;
    }
    .action-btn.edit { background: #dbeafe; }
    .action-btn.add { background: #d1fae5; }
    .action-btn.delete { background: #fee2e2; }
    .action-btn.move { background: #fef3c7; }
    .indent-1 { padding-left: 40px !important; }
    .indent-2 { padding-left: 64px !important; }
    .workflow-step {
        background: #f8fafc;
        border-radius: 10px;
        padding: 16px;
        text-align: center;
    }
    .step-number {
        width: 28px;
        height: 28px;
        background: #2563eb;
        color: white;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 14px;
        font-weight: 600;
        margin-bottom: 8px;
    }
    .uri-preview {
        background: #f8fafc;
        border: 1px dashed #cbd5e1;
        border-radius: 8px;
        padding: 12px;
        font-family: monospace;
        font-size: 12px;
        color: #64748b;
        word-break: break-all;
    }
    .uri-preview .generated { color: #059669; font-weight: 500; }
</style>
""", unsafe_allow_html=True)

# Header
st.title("🌳 Tree++ Actions Widget")
st.markdown("**Direct Triplestore Integration** — No Rule Engine Required")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["🎨 UI Design", "⚙️ Approaches", "📋 JSON Schema", "📊 Comparison"])

# Tab 1: UI Design
with tab1:
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("Interactive Tree Widget")
        
        # Tree visualization
        st.markdown("""
        <div class="tree-container">
            <div class="tree-header">📁 Taxonomy Tree</div>
            <div class="node-row">
                <span class="node-icon">▼ 📁</span>
                <span class="node-label"><strong>Infrastructure</strong></span>
                <span class="node-badge">4 items</span>
                <button class="action-btn edit">✏️</button>
                <button class="action-btn add">➕</button>
                <button class="action-btn move">↗️</button>
                <button class="action-btn delete">🗑️</button>
            </div>
            <div class="node-row indent-1">
                <span class="node-icon">📄</span>
                <span class="node-label">Roads</span>
                <button class="action-btn edit">✏️</button>
                <button class="action-btn add">➕</button>
                <button class="action-btn delete">🗑️</button>
            </div>
            <div class="node-row indent-1">
                <span class="node-icon">📄</span>
                <span class="node-label">Bridges</span>
                <button class="action-btn edit">✏️</button>
                <button class="action-btn add">➕</button>
                <button class="action-btn delete">🗑️</button>
            </div>
            <div class="node-row indent-1 selected">
                <span class="node-icon">▶ 📁</span>
                <span class="node-label"><strong>Utilities</strong></span>
                <span class="node-badge">2 items</span>
                <button class="action-btn edit">✏️</button>
                <button class="action-btn add">➕</button>
                <button class="action-btn move">↗️</button>
                <button class="action-btn delete">🗑️</button>
            </div>
            <div class="node-row">
                <span class="node-icon">▶ 📁</span>
                <span class="node-label"><strong>Buildings</strong></span>
                <span class="node-badge">12 items</span>
                <button class="action-btn edit">✏️</button>
                <button class="action-btn add">➕</button>
                <button class="action-btn move">↗️</button>
                <button class="action-btn delete">🗑️</button>
            </div>
            <div class="node-row">
                <span class="node-icon">▶ 📁</span>
                <span class="node-label"><strong>Equipment</strong></span>
                <span class="node-badge">8 items</span>
                <button class="action-btn edit">✏️</button>
                <button class="action-btn add">➕</button>
                <button class="action-btn move">↗️</button>
                <button class="action-btn delete">🗑️</button>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Workflow
        st.subheader("⚡ Action Workflow")
        cols = st.columns(5)
        steps = [
            ("1", "User Click", "Button triggers action"),
            ("2", "Generate URI", "UUID-based URI created"),
            ("3", "Show Modal", "Collect input/confirm"),
            ("4", "Execute SPARQL", "INSERT/DELETE/UPDATE"),
            ("5", "Refresh Tree", "Publish timestamp")
        ]
        for col, (num, title, desc) in zip(cols, steps):
            with col:
                st.markdown(f"""
                <div class="workflow-step">
                    <div class="step-number">{num}</div>
                    <div><strong>{title}</strong></div>
                    <div style="font-size: 12px; color: #64748b;">{desc}</div>
                </div>
                """, unsafe_allow_html=True)
    
    with col2:
        st.subheader("Action Buttons")
        st.markdown("""
        | Button | Action |
        |--------|--------|
        | ✏️ | Edit properties |
        | ➕ | Add child node |
        | ↗️ | Move/reparent |
        | 🗑️ | Delete (confirm) |
        """)
        
        st.subheader("Context Menu")
        st.markdown("""
        - ➕ Add Child
        - ✏️ Edit Properties
        - 📋 Duplicate
        - ↗️ Move to...
        - 🔗 Copy URI
        - 🗑️ Delete
        """)
        
        st.subheader("Try: Add Node")
        with st.form("add_node"):
            parent = st.text_input("Parent Node", value="Infrastructure / Utilities", disabled=True)
            label = st.text_input("Label", placeholder="Enter concept name...")
            
            if label:
                import uuid
                new_uri = f"http://ont.amsterdam.nl/otl/concept/{str(uuid.uuid4())[:8]}"
                st.markdown(f"""
                <div class="uri-preview">
                    <strong>Generated URI:</strong><br>
                    {new_uri.rsplit('/', 1)[0]}/<span class="generated">{new_uri.rsplit('/', 1)[1]}</span>
                </div>
                """, unsafe_allow_html=True)
            
            submitted = st.form_submit_button("Create Node", type="primary")
            if submitted and label:
                st.success(f"✅ Created node: {label}")

# Tab 2: Approaches
with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Approach A: Generic SPARQL")
        st.markdown("*Full flexibility — write your own queries*")
        st.code("""{
  "type": "sparql-update",
  "query": "INSERT DATA { ... }",
  "graph": "{{ontologyGraph}}"
}""", language="json")
        
        st.markdown("""
        ✅ Maximum flexibility  
        ✅ Any operation possible  
        ❌ Requires SPARQL knowledge  
        ❌ More error-prone
        """)
    
    with col2:
        st.subheader("Approach B: Preset Functions")
        st.markdown("*Select from 5-6 predefined operations*")
        st.code("""{
  "type": "preset",
  "operation": "CREATE_NODE",
  "label": "{{inputValue}}"
}""", language="json")
        
        st.markdown("""
        ✅ Easy to configure  
        ✅ Validated inputs  
        ❌ Limited to preset ops  
        ❌ Less flexible
        """)
    
    st.markdown("---")
    st.subheader("Actions Comparison")
    st.markdown("""
    | Action | Approach A (Generic) | Approach B (Preset) |
    |--------|---------------------|---------------------|
    | **Add Node** | `sparql-update` with INSERT | `preset: CREATE_NODE` |
    | **Delete Node** | `sparql-update` with DELETE | `preset: DELETE_NODE` |
    | **Edit Property** | `sparql-update` DELETE/INSERT | `preset: MODIFY_PROPERTY` |
    | **Move Node** | `sparql-update` change parent | `preset: MOVE_NODE` |
    | **Generate URI** | `generate-uri` action | Built into CREATE_NODE |
    | **Custom Query** | ✅ Full SPARQL support | ❌ Not available |
    """)
    
    st.info("💡 **Recommendation:** Hybrid — Presets for common ops, Generic for advanced users")

# Tab 3: JSON Schema
with tab3:
    st.subheader("Schema Diagram")
    st.markdown("""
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
    """)
    
    st.subheader("Properties")
    st.markdown("""
    | Property | Type | Description |
    |----------|------|-------------|
    | `icon` | string | Button icon (radix-* or fa-*) |
    | `label` | string | Tooltip text |
    | `hidden` | bool/string | Conditional visibility |
    | `confirmation` | object | `{message, yesLabel, noLabel}` |
    | `actions` | array | Sequential action list |
    """)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Approach A Example")
        st.code("""{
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
      "query": "INSERT DATA { <{{newUri}}> a owl:Class }"
    },
    { "type": "publish", "topic": "refresh", "value": "{{timestamp}}" }
  ]
}""", language="json")
    
    with col2:
        st.subheader("Approach B Example")
        st.code("""{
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
}""", language="json")

# Tab 4: Comparison
with tab4:
    st.subheader("Summary Comparison")
    
    comparison_data = {
        "Aspect": ["Flexibility", "Ease of Use", "Error Risk", "Config Size", "SPARQL Required"],
        "Approach A (Generic)": ["🟢 High", "🟡 Medium", "🔴 Higher", "Larger", "Yes"],
        "Approach B (Preset)": ["🟡 Medium", "🟢 High", "🟢 Lower", "Smaller", "No"]
    }
    st.table(comparison_data)
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Available Presets (Approach B)")
        presets = ["CREATE_NODE", "DELETE_NODE", "MODIFY_PROPERTY", "MOVE_NODE", "DUPLICATE_SUBTREE", "GENERATE_URI"]
        for p in presets:
            st.code(p, language="text")
    
    with col2:
        st.subheader("URI Patterns")
        patterns = [
            ("UUID", "{{baseUri}}/{{uuid}}"),
            ("Sequence", "{{baseUri}}/{{type}}/{{sequence}}"),
            ("Hash", "{{baseUri}}/{{hash:label}}")
        ]
        for name, pattern in patterns:
            st.markdown(f"**{name}:** `{pattern}`")
    
    st.markdown("---")
    st.subheader("🚀 Next Steps")
    st.markdown("""
    1. ✅ Review & approve approach (A, B, or Hybrid)
    2. 🎨 Finalize UI based on wireframe
    3. 📐 Complete JSON schema specification
    4. 🔧 Implementation sprint
    """)

# Footer
st.markdown("---")
st.markdown("**Files:** [Tree_Actions_Wireframe.html](Tree_Actions_Wireframe.html) | [Tree_Actions_Presentation.pptx](Tree_Actions_Presentation.pptx)")
