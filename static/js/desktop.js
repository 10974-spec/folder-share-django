// Desktop icon dragging
let draggedItem = null;

document.addEventListener('DOMContentLoaded', function() {
    const icons = document.querySelectorAll('.desktop-icon');
    
    icons.forEach(icon => {
        icon.setAttribute('draggable', true);
        
        icon.addEventListener('dragstart', function(e) {
            draggedItem = this;
            setTimeout(() => this.style.opacity = '0.5', 0);
        });
        
        icon.addEventListener('dragend', function() {
            this.style.opacity = '1';
            draggedItem = null;
        });
        
        icon.addEventListener('dragover', function(e) {
            e.preventDefault();
        });
        
        icon.addEventListener('drop', function(e) {
            e.preventDefault();
            if (draggedItem && draggedItem !== this) {
                const desktop = document.querySelector('.desktop-icons');
                const iconsArray = Array.from(desktop.children);
                const thisIndex = iconsArray.indexOf(this);
                const draggedIndex = iconsArray.indexOf(draggedItem);
                
                if (thisIndex > draggedIndex) {
                    desktop.insertBefore(draggedItem, this.nextSibling);
                } else {
                    desktop.insertBefore(draggedItem, this);
                }
            }
        });
    });
});

// User search functionality
function searchUsers(input) {
    if (input.value.length > 2) {
        fetch(`/sharing/get-users/?q=${encodeURIComponent(input.value)}`)
            .then(response => response.json())
            .then(users => {
                const suggestions = document.getElementById('user-suggestions');
                suggestions.innerHTML = '';
                users.forEach(user => {
                    const div = document.createElement('div');
                    div.className = 'suggestion-item';
                    div.textContent = user.username;
                    div.onclick = function() {
                        addUserTag(user.username);
                        suggestions.innerHTML = '';
                    };
                    suggestions.appendChild(div);
                });
            });
    }
}

function addUserTag(username) {
    const tagsContainer = document.getElementById('user-tags');
    const tag = document.createElement('span');
    tag.className = 'user-tag';
    tag.innerHTML = `${username} <span onclick="removeTag(this)">×</span>`;
    tagsContainer.appendChild(tag);
    
    // Add to hidden input
    const hiddenInput = document.getElementById('selected-users');
    const currentUsers = hiddenInput.value ? hiddenInput.value.split(',') : [];
    if (!currentUsers.includes(username)) {
        currentUsers.push(username);
        hiddenInput.value = currentUsers.join(',');
    }
}

function removeTag(element) {
    const tag = element.parentElement;
    const username = tag.textContent.slice(0, -2);
    tag.remove();
    
    const hiddenInput = document.getElementById('selected-users');
    const currentUsers = hiddenInput.value.split(',');
    const index = currentUsers.indexOf(username);
    if (index > -1) {
        currentUsers.splice(index, 1);
        hiddenInput.value = currentUsers.join(',');
    }
}