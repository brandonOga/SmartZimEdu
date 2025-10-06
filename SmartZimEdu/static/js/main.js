


/*Subject tabs*/

const tabs = document.querySelectorAll('[data-tab-target]')
const tabContents = document.querySelectorAll('[data-tab-content]')

tabs.forEach(tab => {
  tab.addEventListener('click', () => {
    const target = document.querySelector(tab.dataset.tabTarget)
    tabContents.forEach(tabContent => {
      tabContent.classList.remove('active')
    })
    tabs.forEach(tab => {
      tab.classList.remove('active')
    })
    tab.classList.add('active')
    target.classList.add('active')
  })
})



const tabBtns = document.querySelectorAll('[data-tab-target]');

let tabContentz = document.querySelectorAll('[data-tab-content]');

const amountBtns = document.querySelectorAll('.amount-btn');

tabBtns.forEach(btn => {
  btn.addEventListener('click', e => {
    const target = document.querySelector(btn.dataset.tabTarget);

    tabBtns.forEach(tab => tab.classList.remove('active'));
    tabContentz.forEach(tab => tab.classList.remove('active'));
    
    btn.classList.add('active');
    target.classList.add('active');
  });
});

amountBtns.forEach(btn => {
  btn.addEventListener('click', e => {
    document.getElementById('donationAmount').value = btn.dataset.amount;
  });
});

donateForm.addEventListener('submit', e => {
  e.preventDefault();
  
  // get form data
  const name = document.getElementById('name').value;
  const email = document.getElementById('email').value;
  // etc
  
  // submit data
});// JS

// Add selected class to clicked amount button
amountBtns.forEach(btn => {
  btn.addEventListener('click', e => {

    // Remove selected from all amounts
    amountBtns.forEach(btn => btn.classList.remove('selected'));
    
    // Add selected to clicked amount
    btn.classList.add('selected');
    
    // Set donation amount
    document.getElementById('donationAmount').value = btn.dataset.amount;
    
    // Display amount in label
    const selectedAmount = document.querySelector('.amount-btn.selected').textContent;
    document.getElementById('selectedAmount').textContent = selectedAmount;
  });
});

// JS

const currencySelect = document.getElementById('currency');

// Object with amount values for each currency 
const amounts = {
  USD: [10, 25, 50, 75, 100],
  ZAR: [50, 100, 150, 200, 250],
  ZWL: [100000, 150000, 250000, 500000, 750000]
};

// Update amounts on currency change
currencySelect.addEventListener('change', () => {
  const currency = currencySelect.value;
  
  // Loop through amount buttons
  amountBtns.forEach((btn, i) => {
    const amount = amounts[currency][i];
    btn.textContent = `${amount}${currency}`;
    btn.dataset.amount = amount;
  });
});





/*Student dashboard*/
function openTab(evt, tabName) {
    var i, tabcontent, tablinks;
    tabcontent = document.getElementsByClassName("tabcontent");
    for (i = 0; i < tabcontent.length; i++) {
        tabcontent[i].style.display = "none";
    }
    tablinks = document.getElementsByClassName("tablinks");
    for (i = 0; i < tablinks.length; i++) {
        tablinks[i].className = tablinks[i].className.replace(" active", "");
    }
    document.getElementById(tabName).style.display = "block";
    if (evt) {
        evt.currentTarget.className += " active";
    } else {
        var defaultTab = document.querySelector(`.tablinks[onclick*='${tabName}']`);
        if (defaultTab) {
            defaultTab.className += " active";
        }
    }
}


/*My subjects section*/


function openTabs(evt, tabName) {

  var i, tabPanel, tabButtons;

  tabPanel = document.getElementsByClassName("tab-panel");
  for (i = 0; i < tabPanel.length; i++) {
    tabPanel[i].style.display = "none";
  }
  
  tabButtons = document.getElementsByClassName("tab-button");
  for (i = 0; i < tabButtons.length; i++) {
    tabButtons[i].className = tabButtons[i].className.replace(" active", "");
  }

  document.getElementById(tabName).style.display = "block";
  evt.currentTarget.className += " active";

}

document.getElementById("in-progress").style.display = "block";
document.getElementsByClassName("tab-button")[0].className += " active"; 





















