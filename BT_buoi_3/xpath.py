1. Mangage Clients
//span[normalize-space()="Manage Clients"]
//a[@class="pc-link"]/following::span[normalize-space()="Manage Clients"]
//span[@class="pc-micon"]/following-sibling::span[normalize-space()="Manage Clients"]

//a[@href="https://hrm.anhtester.com/erp/clients-list"]
//span[normalize-space()="Manage Clients"]/parent::a

2. Add new
//a[@href="#add_form" and contains(normalize-space(), "Add New") ]
//div[@class="card-header-right"]/child::*[contains(normalize-space(),"Add New")]

3
First Name
//input[@placeholder="First Name"]
//div[@class="input-group-prepend"]/following-sibling::input[@placeholder="First Name"]

Last Name
//input[@placeholder="Last Name"]
//div[@class="input-group-prepend"]/following-sibling::input[@placeholder="Last Name"]

Password
//input[@placeholder="Password"]
//div[@class="input-group-prepend"]/following-sibling::input[@placeholder="Password"]

Contact Number
//input[@placeholder="Contact Number"]
//div[@class="form-group"]/child::input[@placeholder="Contact Number"]

Email
//input[@placeholder="Email"]
//div[@class="input-group-prepend"]/following-sibling::input[@placeholder="Email"]

Username
//input[@placeholder="Username"]
//div[@class="input-group-prepend"]/following-sibling::input[@placeholder="Username"]

Reset
//button[@type="reset"]
//div[@class="card-footer text-right"]/child::button[@type="reset"]

Save
//div[@class="card-footer text-right"]/button[@type="submit"]
//div[@class="card-footer text-right"]/child::button[@type="submit"]

Attachment
//input[@type="file"]
//div[@class="custom-file"]/child::input[@type="file"]

Gender
//span[@role="presentation"]
//span[@role="combobox"]/child::span[@role="presentation"]

//li[normalize-space()="Male"]
//ul[@id="select2-gender-ix-results"]/child::li[normalize-space()="Male"]

//li[normalize-space()="Female"]
//ul[@id="select2-gender-ix-results"]/child::li[normalize-space()="Female"]