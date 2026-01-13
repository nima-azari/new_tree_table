
title: Tree++
created at: Mon Jul 28 2025 09:07:03 GMT+0000 (Coordinated Universal Time)
updated at: Mon Jul 28 2025 11:01:09 GMT+0000 (Coordinated Universal Time)
---

# Tree++

***

**Duplicate of:**

***

**Definition:**

The Tree++ widget can be used so display hierarchical relations with parents and children structure. The Tree++ widget can be used to select multiple values at the same time in comparison to the previous version ([Tree](https://slite.com/api/public/notes/4MbrVUofJP6120/redirect) widget).

***

**Image:**

![image.png](media_Tree++/fSbYaWaL1nN4E9-image.png)

***

An example app for the Tree++ widget can be found here: https://app.wistor.nl/projects/jeffreys-sandbox/O4LWC/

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

| Title                                                | Example                | Description                                                                                                         |
| ---------------------------------------------------- | ---------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Tree selection mode                                  | Multiple               | Defines how you want to select rows in the tree (disabled, single for one row and multiple for selecting multiple). |
| Enable checkboxes                                    | True                   | If true, checkboxes will be shown in front of the rows.                                                             |
| Checkbox presentation                                | Aligned                | If aligned, they will be shown below each other, if nested, they will move with the indent of the row.              |
| Topic to publish selected item to                    | outputVariable         | Variable name to which the URI will be published                                                                    |
| Topic to publish selected items to                   | outputVariables        | Variable name to which the comma delimited URI's will be published to of the selected items, in string format.      |
| Topic to publish checked items to                    | checkedOutputVariables | Variable name to which the comma delimited URI's will be published to of the checked items, in string format.       |
| How to publish checked items                         |                        |                                                                                                                     |
| Listen topic for item selection                      | inputVariable          | Variable name that is used to decide the input URI for the row                                                      |
| Listen topic for multiple item selection             | inputVariables         | Variable name that is used for when multiple items are used as input                                                |
| Listen topic for checking items                      | checkedInputVariables  | Variable name for selecting checkboxes when multiple items are used as input                                        |
| Behaviour for automatically revealing selected items | Do not reveal          | Decides whether the child nodes are revealed to the user before selecting the parent                                |
| How to set mulit value parameters                    | csv as uri             | For input and output values, this decides how multiple values will be put into the variable.                        |

<u>*Query*</u>

The query can be configured by creating parent - child relations, using URI values for both of them. In case the node should be displayed on a top level of the tree, the parentUri could be left empty to make sure the node is shown on top. Next to URI values for both of these, the following values could be expected from the query:

| Value           | Type              | Mandatory | Explanation                                          |
| --------------- | ----------------- | --------- | ---------------------------------------------------- |
| uri             | URI Value         | Yes       | URI of the selected item                             |
| label           | String Text       | Yes       | Label to display in the row for this item            |
| parentUri       | URI Value         | Yes       | URI of the item one layer above                      |
| icon            | Picklist of Icons |           | Icon displayed next to the item                      |
| iconColor       | Hex Format        |           | Color of this icon                                   |
| iconSize        | Pixels            |           | Size of this icon                                    |
| tooltip         | String Text       |           | Text shown when hoovering over this row              |
| color           | Hex Format        |           | Color of the row, when the item is selected          |
| defaultChecked  | Boolean           |           | (Not sure if this is working)                        |
| rightLabel      | String Text       |           | Text that is shown on the right side of the row      |
| rightLabelColor | Hex Format        |           | Color of the text shown on the right side of the row |
| rightIcon       | Picklist of Icons |           | Icon shown on the right side of the row              |
| rightIconColor  | Hex Format        |           | Color of this icon                                   |
| rightIconSize   | Pixels            |           | Size of this icon                                    |
|                 |                   |           |                                                      |

Example:

```sparql
select ?uri ?label ?parentUri ?icon ?iconColor ?tooltip ?color ?defaultChecked ?rightLabel ?rightLabelColor ?rightIcon  ?rightIconColor ?rightIconSize
where {
  VALUES(?uri ?label ?parentUri ?icon ?iconColor ?tooltip ?color ?defaultChecked ?rightLabel ?rightLabelColor ?rightIcon ?rightIconColor ?rightIconSize)
  {
    (<http://wistor.nl/dog> "Dog" undef "fa-dog" "green" "Select the dog" "green" true "Pluto" "green" "fa-paw" "green" "10px")
    (<http://wistor.nl/cat> "Cat" <http://wistor.nl/dog> "fa-cat" "blue" "Select the cat" "blue" false "Garfield" "blue" "fa-paw" "blue" "8px")
    (<http://wistor.nl/otter> "Otter" <http://wistor.nl/dog> "fa-otter" "red" "Select the otter" "red" false "Otto" "red" "fa-paw" "red" "9px")
  }
}
```

          