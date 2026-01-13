
title: Table++
created at: Wed Sep 04 2024 08:42:52 GMT+0000 (Coordinated Universal Time)
updated at: Thu Oct 16 2025 13:10:04 GMT+0000 (Coordinated Universal Time)
---

# Table++

***

**Duplicate of:**

***

**Definition:**

This widget is meant to be used for creating Tables. Compared to the other table widgets, this widget has some additional settings that are not available in all widgets. Examples of them are filtering and sorting the outcomes and selecting multiple rows.

***

**Image:**

![image.png](media_Table++/tbaP4QywytOwUa-image.png)

***

<u>The basic configurations of the widget are shown below:</u>

*Default Configurations:*

| Configuration                                                 | Example                            | Description                                                                                                                                                                                                                                               |
| ------------------------------------------------------------- | ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Panel Style                                                   | Three color template               | Style that is used within the widget and will impact the look of the widget.                                                                                                                                                                              |
| Panel Style (noScrollbars)                                    | noScrollbars                       | If the value is noScrollbars, there will not be any scrollbars shown for this widget.                                                                                                                                                                     |
| Title Menubar                                                 | A Beautiful Title                  | Title that will be shown on top of the selected widget.                                                                                                                                                                                                   |
| Info Popup Menubar                                            |                                    |                                                                                                                                                                                                                                                           |
| Give primary action color                                     | True/False                         | When the value is set to true, the background color of specific widgets will be set to the primary action color defined in the app variables, as long as "Three color template" is selected in the widget. This is the case for:<br />- Select Box Widget |
| User interaction disabled while other widgets are loading     | True/False                         | When the value is set to true, the user can’t interact with this widget if other widget(s) on the app are loading.                                                                                                                                        |
| Widget blocks user interaction on other widgets while loading | True/False                         | When the value is set to true, the user can’t interact with other widgets on the app when this widget is loading.                                                                                                                                         |
| Hide this panel                                               |                                    |                                                                                                                                                                                                                                                           |
| Comma separated values that needs to have a value             | parameterOneName, parameterTwoName | Name(s) of parameters that need to have a value in order to show this widget. If the parameters have no value, the widget will not be shown to the user.                                                                                                  |

*Styling Configurations:*

| Title                     | Example | Description                                                                                                                                                                                                                                                                              |
| ------------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Final \[...] border radius | 12px    | The edge of the border of one of the four corners of the widget can be decided by this configuration. When using 0 it will return a perpendicular corner. When using 12px it will return a rounded corner. The number before the px can be changed to change the rounding of the corner. |
|                           |         |                                                                                                                                                                                                                                                                                          |
|                           |         |                                                                                                                                                                                                                                                                                          |

*Widget Configurations:*

| Title                                            | Example                | Description                                                                                                                                                                          |
| ------------------------------------------------ | ---------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Topic in which the item URI is published         | outputVariableURI      | The variable into which the URI is published when clicking a row in the Table. The field you click on should have a connection to {{field}}\_URI in the query for the configuration. |
| Hide column headers                              | True / False           | If set to true, the column headers will not be shown in the table                                                                                                                    |
| Enable Global Filter                             | True / False           | If set to true, a search bar appears to filter on values in the table                                                                                                                |
|                                                  |                        |                                                                                                                                                                                      |
| Limit Global Filtering to specific identifier(s) | user,message           | You could limit the columns on which the search will be applied                                                                                                                      |
|                                                  |                        |                                                                                                                                                                                      |
| Enable Pagination                                | True / False           | If set to true, the results will be put into separate "pages" of the table based on the input numbers per page.                                                                      |
|                                                  |                        |                                                                                                                                                                                      |
| Maximum number of rows                           | 50                     | The amount of rows before the table should cut-off to the next page. This should be an integer value.                                                                                |
|                                                  |                        |                                                                                                                                                                                      |
| Row selection mode                               | Single row (highlight) | Gives the user the option to select one row, select multiple rows or select no rows at all to publish the URI into.                                                                  |
|                                                  |                        |                                                                                                                                                                                      |
| variable name from the Sparql query              | output\_URI             | The name assigned to in the Table widget that should decide what value is published into the selected "topic"                                                                        |
|                                                  |                        |                                                                                                                                                                                      |
| Variable to listen to for row selection          | inputVariable          | An external variable that would highlight a specific row based on the URI selected                                                                                                   |
|                                                  |                        |                                                                                                                                                                                      |
| Topic to publish last selected row to            | outputVariable         | The variable into which the URI is published when clicking a row in the Table.                                                                                                       |
|                                                  |                        |                                                                                                                                                                                      |
| Topic to publish selected rows to                | outputVariables        | The variable into which the URI is published when clicking a row in the Table. This can store multiple variables and will be used in a string separated by a comma.                  |
|                                                  |                        |                                                                                                                                                                                      |
| For multiple selections: how to set parameters   |                        |                                                                                                                                                                                      |
| enable mock actions                              |                        |                                                                                                                                                                                      |
| column config                                    |                        |                                                                                                                                                                                      |

#### *Query Configuration*

Within the query different columns can be defined as variables with a name ?{{name}}. For the values in the column it is both possible to add both a URI link by creating a variable ?{{name}}\_URI, which could be used within the app or an URL link by creating a variable ?{{name}}\_URL, which will redirect you to the URL.

> \[!NOTE]
> Note that if both URI and URL modifiers are there for that Query variable, the clicking behavior depends on whether a publish Topic exists for the column of the query variable:
> If so, clicking will publish the value of URI to that topic
> If not, clicking will direct the page to the value of that URL

Additionaly you could use {{name}\_icon to add an icon according to fontawesome.com. By using {{name}}\_iconColor or {{name}}\_iconSize you can define the color and size as well.

By using the URI

`<https://app.wistor.nl/servlets/cgi/download/{{repo}}/{{filename}}>`

You could create a download link retrieved from GraphDB by filling in your Repo and the Filename. Below an example is shown of how the query is created:

```sparql
select ?name ?nameURI ?valueName ?valueName_URL where{
  {
    bind("Row 1" as ?name)
    bind(<https://app.wistor.nl/row1> as ?nameURI)
    bind("Value" as ?valueName)
    bind(<https://app.wistor.nl/value> as ?valueName_URL)
  }
  union
  {
    bind("Row 2" as ?name)
    bind(<https://app.wistor.nl/row2> as ?nameURI)
    bind("Value" as ?valueName)
    bind(<https://app.wistor.nl/servlets/cgi/download/repo/filename> as ?valueName_URL)
  }
}
```

```sparql
select * where {
    VALUES (?user ?user_icon ?user_iconColor ?user_URL ?user_iconSize ?name ?msg ?msg_URI) {
        ('User 1' 'fa-face-rolling-eyes' '#cd6d6d' '' '2rem' 'User 1' 'Message for User 1' 'https://google.com')
e        ('User 2' 'fa-person-falling-burst' '#cd6d6d' '' '2rem' 'User 2' 'Message for User 2' undef)
    }
}
```

#### *Column Configuration*

To use the variables that are defined in the query, Sparql columns should be defined in the column section of the configuration. This could be done by using the "Auto Fill" option or by manually using the "Add Sparql column" options next to it. When creating the column different fields can be filled in related to the variable:

* Sparql variable name: The name of the variable that is used in the query
* Header label: The header that will be shown in the table itself
* Topic to publish:
* Column width: The width of the specified column (Any of the css units as described below). This can only be set when there is enough space for the column to fully appear. And not the full width of the table is used, which makes a scrollbar appear.
* Filter features: Add filters on top of the column if set to true
* Sort features: Add sorting options on top of the column if set to true

You could order the columns in the table by rearranging the order of the created column configurations.

![image.png](media_Table++/R4-dqp0dCsZudd-image.png)

**Row Editing relevant fields**

The following fields appears when `Edit features` of a column is enabled. Some fields are mandatory to make the editing work.

When a row edit change is submitted, a bunch of SPARUL queries (deletion of the old values and insertion of new values) are executed based, where the values of the following 3 fields will be used:

* **Graph**: The URI of the graph that contains the node without diamond brackets. (possible to do pubsub interpolation). This overwrites the default Graph. The value of the default Graph is used if this field is left empty.
* **Subject**: \[Mandatory] The URI of the subject without diamond brackets. Usually one of the output variable from the main SPARQL query. e.g. If the main SPARQL is `select ?target where { ?target ?predicate ?object}`. This field can be filled with `{{target}}`
* **Predicate**: \[Mandatory] The URI of the predicate without diamond brackets.

The following fields defines how the input should look like for cell to edit

* **Input field type**
  * single-line textfield:
    * the saved object type can be selected in the Object type field (as of 20250318 only the string type is supported)
  * multi-line textfield
    * allows multi-line editting
    * user can adjust the textbox size. And the textbox auto-resizes
    * the saved object type is always **string**
  * searchable dropdown

![image.png](media_Table++/iT_hPPLKG_hzjH-image.png)

![image.png](media_Table++/o_62N1gnjqRfvx-image.png)

```
    - The items are defined by the results from the SPRQL Query in the editor below
    - The query must have `?value` output variable. If the `?label` output variable is defined the items will show the labels but the value will be submitted for saving.
    - the save object type **is the same as the original object type**
    - we recommend putting the line `#nocache` in the query, as otherwise the dropdown options might not be up-to-date.
```

* **Object type**: Only available for single-line text field. After editting the type of the saved object will be converted to the type specified in this field. E.g. If this field is 'string', an int value got changed saved in the table, that int was converted to string.
* **Behaviour when empty field**
  * disallow empty field
  * remove triple if empty field
  * update as empty string

**Publish Actions**

Next to showing the column values in the table, it is also possible to add action fields to the table. This could be done by creating "Add Action column" fields. These could be separated into "publish actions" or "start rule actions".

| Field  | Values                      | Explanations                                                                                    |     |
| ------ | --------------------------- | ----------------------------------------------------------------------------------------------- | --- |
| value  | Query Variable<br />String  | Value that is put into the variable, this could be either from the query or a fixed value.      |     |
| topic  | String                      | Variable to which the above value is sent                                                       |     |
| type   | publish                     | Always publish for this aciton                                                                  |     |
| label  | String                      | The label that is displayed when hoovering over the item                                        |     |
| icon   | String (example fa-...)     | Icon from a list of possible icons, for example fontawesome.com                                 |     |
| hidden | Boolean<br />Query Variable | If value is true / filled then hide the icon, if the value is false / empty then show the icon. |     |

An example of a publish action would look as follows:

```json
{
  "buttons": [
    {
      "actions": [
        {
          "value": "{{parameter}}",
          "topic": "outputVariable",
          "type": "publish"
        }
      ],
      "label": "Action Label",
      "icon": "fa-play",
      "hidden": true
    }
  ],
  "width": "auto",
  "label": "Some text",
  "id": "3331c5d0-eeeb-4539-b04a-8028a2642565"
}
```

In this example {{parameter}} is derived from the query and should have the same name as a query variable. The topic "outputVariable" is a variable outside of the query to which the value is being published. The icon could be used to show a specific icon in the action column that could be clicked to start an action.

**Start Rule Actions**

An example of a start rule action would look as follows:

```json
{
  "id": "30cca1a7-c9c9-4c1d-bbeb-be6b24136956",
  "label": "Actions",
  "width": "150px",
  "buttons": [
    {
      "icon": "fa-star",
      "actions": [
        {
          "type": "start-rule",
          "startRule": "rule_name",
          "parameters": {
            "someParameter": "{{parameter}}"
          },
          "timestampVariable": "update"
        }
      ]
    }
  ]
}
```

In this query, again a {{parameter}} is used based on the query. The startRule can be used to select a rule that should be run when clicking on the action icon. The timestampVariable will be updated with the timestamp of performing the action.

# \[not live yet] Mutation logs

There are some settings for mutation logs as triples, which become available when enabling row editing. These can be used when this information is relevant to your application.

See [Mutation log triples for edits](https://slite.com/api/public/notes/vC14CEJpHt-yG3/redirect) for the details.

          