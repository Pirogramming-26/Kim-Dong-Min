window.onload=function(){

    const pw_show_hide = document.querySelector('.pw_show_hide')
    const input_id = document.querySelector('input[type=text]')
    const input_pw = document.querySelector('input[type=password]')
    const id_error = document.querySelector('.id_error')
    const pw_error = document.querySelector('.pw_error')
    console.log(pw_show_hide, input_id, input_pw, id_error, pw_error)

    input_id.addEventListener('click',function(){
        id_error.style.display='block'
    })
    input_pw.addEventListener('click',function(){
        pw_error.style.display='block'
    })

    let i = true
    pw_show_hide.addEventListener('click',function(){
        if(i==true){
            pw_show_hide.style.backgroundPosition='-126px 0'
            i=false

            input_pw.type = 'text'
        }else{
            pw_show_hide.style.backgroundPosition='-105px 0'
            i=true

            input_pw.type = 'password'
        }
    })

    input_id.addEventListener('input', function(){
        if(input_id.value.trim() !== ''){
            id_error.style.display = 'none'
        }else{
            id_error.style.display = 'block'
        }
    })

    input_pw.addEventListener('input', function(){
        if(input_pw.value !== ''){
            pw_error.style.display = 'none'
        }else{
            pw_error.style.display = 'block'
        }
    })
}//onload end