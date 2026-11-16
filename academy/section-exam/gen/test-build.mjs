import {execSync} from 'node:child_process'
execSync('npm run build',{stdio:'inherit',env:{...process.env,VITE_TG_BOT_TOKEN:'test-fixture',VITE_TG_ADMIN_ID:'123'}})
