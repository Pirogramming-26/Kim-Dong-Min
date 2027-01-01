document.querySelectorAll('.star-form').forEach(form => {
    form.addEventListener('submit', async function (event) {
        event.preventDefault();

        const button = form.querySelector('.star-button');
        const count = form.closest('.star-widget')
                          .querySelector('.star-count');
        const csrfToken = form.querySelector('[name=csrfmiddlewaretoken]').value;

        button.disabled = true;

        try {
            const response = await fetch(form.action, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken
                }
            });

            if (response.redirected) {
                window.location.href = form.dataset.loginUrl;
                return;
            }

            if (!response.ok) {
                throw new Error('찜하기 요청 실패');
            }

            const data = await response.json();

            button.textContent = data.starred ? '★' : '☆';

            count.textContent = data.star_count;

        } catch (error) {
            alert('찜하기 처리 중 오류가 발생했습니다.');
        } finally {
            button.disabled = false;
        }
    });
});

document.querySelectorAll('.interest-form').forEach(form => {
    form.addEventListener('submit', async function (event) {
        event.preventDefault();

        const action = event.submitter.value;
        const value = form.querySelector('.interest-value');
        const csrfToken = form.querySelector('[name=csrfmiddlewaretoken]').value;
        const buttons = form.querySelectorAll('button');

        buttons.forEach(button => button.disabled = true);

        try {
            const response = await fetch(form.action, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrfToken
                },
                body: new URLSearchParams({
                    action: action
                })
            });

            if (response.redirected) {
                window.location.href = form.dataset.loginUrl;
                return;
            }

            if (!response.ok) {
                throw new Error('관심도 변경 실패');
            }

            const data = await response.json();

            value.textContent = data.interest;

        } catch (error) {
            alert('관심도 변경 중 오류가 발생했습니다.');
        } finally {
            buttons.forEach(button => button.disabled = false);
        }
    });
});